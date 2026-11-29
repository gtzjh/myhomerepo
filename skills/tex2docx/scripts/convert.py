"""Pandoc 转换管道：调用 Pandoc 将预处理后的 LaTeX 导出文本转换为 DOCX 文档。"""

from __future__ import annotations

import argparse
import os
import shutil
import subprocess
from collections import Counter
from pathlib import Path
from xml.etree import ElementTree
from zipfile import ZipFile

from bibtex import build_citation_sort_map
from latex_preprocess import prepare_export
from utils import fail, log, required_file, resolve_pandoc


def inspect_docx(path: Path) -> None:
    """Report structural issues without changing the generated document."""
    with ZipFile(path) as archive:
        documents = [ElementTree.fromstring(archive.read("word/document.xml"))]
        documents.extend(
            ElementTree.fromstring(archive.read(name))
            for name in archive.namelist()
            if name.startswith("word/") and name.endswith(".xml")
            and name != "word/document.xml"
        )
    ns = {
        "w": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
        "m": "http://schemas.openxmlformats.org/officeDocument/2006/math",
    }
    names = Counter(
        node.get(f"{{{ns['w']}}}name")
        for document in documents
        for node in document.findall(".//w:bookmarkStart", ns)
    )
    anchors = {
        node.get(f"{{{ns['w']}}}anchor")
        for document in documents
        for node in document.findall(".//w:hyperlink", ns)
    } - {None}
    for name in sorted(anchors - names.keys()):
        log(f"WARNING: Internal link has no bookmark target: {name}")
    for name, count in names.items():
        if count > 1:
            log(f"WARNING: Duplicate bookmark target: {name}")
        if name and name.startswith("latexdocx__"):
            log(f"WARNING: Unconsumed export marker: {name}")
    empty_bases = 0
    for document in documents:
        for tag in ("sSub", "sSup", "sSubSup"):
            for node in document.findall(f".//m:{tag}", ns):
                base = "".join(item.text or "" for item in node.findall("m:e//m:t", ns))
                if not base.replace("\u200b", "").strip():
                    empty_bases += 1
    if empty_bases:
        log(f"WARNING: Review {empty_bases} math script(s) with empty bases; kept unchanged.")


def load_config(config_path: Path) -> dict[str, str]:
    """Load flat YAML config file. Returns dict of key-value pairs."""
    config = {}
    if not config_path.is_file():
        return config
    with open(config_path, "r", encoding="utf-8") as f:
        for line in f:
            line = line.strip()
            if not line or line.startswith("#"):
                continue
            if ":" not in line:
                continue
            key, _, value = line.partition(":")
            config[key.strip()] = value.strip()
    return config


def convert(arguments: argparse.Namespace) -> Path:
    script_dir = Path(__file__).resolve().parent
    skill_dir = script_dir.parent
    tex_path = arguments.tex_path.expanduser().resolve()
    article_dir = tex_path.parent
    document_name = tex_path.stem
    bib_path = (
        (arguments.bib_path or article_dir / f"{document_name}.bib")
        .expanduser()
        .resolve()
    )
    output_path = (
        (arguments.output_path or article_dir / f"{document_name}.docx")
        .expanduser()
        .resolve()
    )

    config = load_config(skill_dir / "config.yml")

    reference_docx_default = skill_dir / "assets" / "template" / "pnas.docx"
    if "reference_docx" in config:
        reference_docx_default = skill_dir / config["reference_docx"]
    reference_docx = (
        (arguments.reference_docx_path or reference_docx_default)
        .expanduser()
        .resolve()
    )

    csl_default = skill_dir / "assets" / "csl" / "apa.csl"
    if "csl" in config:
        csl_default = skill_dir / config["csl"]
    csl_path = (
        (arguments.csl_path or csl_default)
        .expanduser()
        .resolve()
    )

    citation_filter_default = script_dir / "citation_links.lua"
    if "citation_links_filter" in config:
        citation_filter_default = skill_dir / config["citation_links_filter"]
    citation_filter = (
        (arguments.citation_links_filter_path or citation_filter_default)
        .expanduser()
        .resolve()
    )

    log("Checking required files...")
    required_file(tex_path, "LaTeX manuscript")
    required_file(bib_path, "bibliography")
    required_file(reference_docx, "DOCX reference template")
    required_file(csl_path, "CSL citation style")
    required_file(citation_filter, "citation link filter")
    if output_path.suffix.lower() != ".docx":
        fail(f"Output path must use the .docx extension: {output_path}")
    if not output_path.parent.is_dir():
        fail(f"Output directory does not exist: {output_path.parent}")

    pandoc_default = "pandoc"
    if "pandoc" in config:
        pandoc_default = config["pandoc"]
    pandoc = resolve_pandoc(arguments.pandoc_path or pandoc_default)
    log(f"Using Pandoc: {pandoc}")
    project_root = Path.cwd().resolve()
    temp_root = project_root / ".latex-to-clean-docx"
    if output_path == temp_root or temp_root in output_path.parents:
        fail(f"Output path must be outside the temporary directory: {output_path}")
    if temp_root.exists() or temp_root.is_symlink():
        log(f"Removing existing temporary path: {temp_root}")
        if temp_root.is_dir() and not temp_root.is_symlink():
            shutil.rmtree(temp_root)
        else:
            temp_root.unlink()
    temp_root.mkdir()
    export_dir = temp_root / "export"
    export_tex_path = export_dir / f"{document_name}_export.tex"
    generated_docx = temp_root / "generated.docx"
    citation_sort_map = temp_root / "citation_sort_keys.tsv"
    replacement_staging = temp_root / "replacement.docx"
    conversion_succeeded = False
    try:
        log("Preparing export copy...")
        export_dir.mkdir(parents=True, exist_ok=True)
        build_citation_sort_map(bib_path, citation_sort_map)
        prepare_export(tex_path, export_tex_path)
        log(f"Using CSL: {csl_path}")
        log("Running Pandoc...")
        pandoc_environment = os.environ.copy()
        pandoc_environment["LATEX_DOCX_CITATION_SORT_KEYS"] = str(citation_sort_map)
        pandoc_environment["TMPDIR"] = str(temp_root)
        pandoc_environment["TEMP"] = str(temp_root)
        pandoc_environment["TMP"] = str(temp_root)
        command = [
            pandoc,
            "--from",
            "latex",
            "--to",
            "docx",
            "--output",
            str(generated_docx),
            "--reference-doc",
            str(reference_docx),
            "--bibliography",
            str(bib_path),
            "--citeproc",
            "--csl",
            str(csl_path),
            "--lua-filter",
            str(citation_filter),
            str(export_tex_path),
        ]
        result = subprocess.run(
            command, cwd=article_dir, text=True, check=False, env=pandoc_environment
        )
        if result.returncode != 0:
            fail(f"Pandoc failed with exit code {result.returncode}.")
        required_file(generated_docx, "generated DOCX")
        inspect_docx(generated_docx)
        shutil.copy2(generated_docx, replacement_staging)
        os.replace(replacement_staging, output_path)
        required_file(output_path, "output DOCX")
        conversion_succeeded = True
        log(f"Wrote {output_path}")
        return output_path
    finally:
        if conversion_succeeded:
            log(f"Removing temporary directory: {temp_root}")
            shutil.rmtree(temp_root)
        elif temp_root.exists():
            log(f"Conversion failed; retained temporary directory: {temp_root}")
