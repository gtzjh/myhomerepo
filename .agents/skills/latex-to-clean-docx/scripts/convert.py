"""Pandoc 转换管道：调用 Pandoc 将预处理后的 LaTeX 导出文本转换为 DOCX 文档。"""

from __future__ import annotations

import argparse
import os
import shutil
import subprocess
from pathlib import Path

from bibliography import detect_bibliography_mode, pandoc_citation_arguments
from bibtex import build_citation_sort_map
from latex_preprocess import prepare_export
from utils import fail, log, required_file, resolve_pandoc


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
    bib_path_explicit = arguments.bib_path is not None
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

    reference_docx_default = skill_dir / "references" / "template" / "pnas.docx"
    if "reference_docx" in config:
        reference_docx_default = skill_dir / config["reference_docx"]
    reference_docx = (
        (arguments.reference_docx_path or reference_docx_default)
        .expanduser()
        .resolve()
    )

    csl_default = skill_dir / "references" / "csl" / "apa.csl"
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
    layout_markers_filter = script_dir / "layout_markers.lua"

    log("Checking required files...")
    required_file(tex_path, "LaTeX manuscript")
    with_bibliography = detect_bibliography_mode(tex_path)
    log(f"Bibliography processing enabled: {with_bibliography}")
    if not with_bibliography and bib_path_explicit:
        fail(
            "--bib-path was provided, but this document has no bibliography "
            "(no citations and no \\printbibliography command). Remove "
            "--bib-path or add citations and \\printbibliography."
        )
    required_file(reference_docx, "DOCX reference template")
    required_file(layout_markers_filter, "layout marker filter")
    if with_bibliography:
        required_file(bib_path, "bibliography")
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
        if with_bibliography:
            build_citation_sort_map(bib_path, citation_sort_map)
            log(f"Using CSL: {csl_path}")
        prepare_export(tex_path, export_tex_path, with_bibliography)
        log("Running Pandoc...")
        pandoc_environment = os.environ.copy()
        if with_bibliography:
            pandoc_environment["LATEX_DOCX_CITATION_SORT_KEYS"] = str(
                citation_sort_map
            )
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
            "--lua-filter",
            str(layout_markers_filter),
            *pandoc_citation_arguments(
                bib_path, csl_path, citation_filter, with_bibliography
            ),
            str(export_tex_path),
        ]
        result = subprocess.run(
            command, cwd=article_dir, text=True, check=False, env=pandoc_environment
        )
        if result.returncode != 0:
            fail(f"Pandoc failed with exit code {result.returncode}.")
        required_file(generated_docx, "generated DOCX")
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
