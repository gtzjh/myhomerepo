"""main 模块的端到端冒烟测试。"""

from __future__ import annotations

import argparse
import pathlib
import shutil
import zipfile

import pytest
from convert import convert

_SCRIPTS_DIR = pathlib.Path(__file__).resolve().parent.parent / "scripts"
_SKILL_DIR = _SCRIPTS_DIR.parent


# ===========================================================================
# Pandoc smoke test (real Pandoc)
# ===========================================================================


@pytest.fixture()
def real_pandoc():
    path = shutil.which("pandoc")
    if path is None:
        pytest.skip("Pandoc is not installed")
    return path


def test_pandoc_smoke(tmp_path, real_pandoc, monkeypatch):
    """End-to-end test with real Pandoc, bundled assets, minimal LaTeX + BibTeX."""
    monkeypatch.chdir(tmp_path)

    tex = tmp_path / "smoke.tex"
    tex.write_text(
        "\\documentclass{article}\n"
        "\\begin{document}\n"
        "Hello \\cite{testkey}.\n"
        "\\printbibliography[heading=none]\n"
        "\\end{document}\n",
        encoding="utf-8",
    )
    bib = tmp_path / "smoke.bib"
    bib.write_text(
        "@article{testkey,\n"
        "  author = {Doe, Jane},\n"
        "  title = {A Test},\n"
        "  journal = {J. Test},\n"
        "  year = {2024},\n"
        "  volume = {1},\n"
        "  pages = {1--10}\n"
        "}\n",
        encoding="utf-8",
    )

    # Use the bundled assets
    skill_dir = _SKILL_DIR
    ref_docx = skill_dir / "references" / "template" / "pnas.docx"
    csl = skill_dir / "references" / "csl" / "pnas.csl"
    lua = _SCRIPTS_DIR / "citation_links.lua"

    if not ref_docx.is_file() or not csl.is_file() or not lua.is_file():
        pytest.skip("Bundled assets not found")

    output = tmp_path / "smoke.docx"
    args = argparse.Namespace(
        tex_path=tex,
        bib_path=bib,
        output_path=output,
        reference_docx_path=ref_docx,
        csl_path=csl,
        citation_links_filter_path=lua,
        pandoc_path=real_pandoc,
    )
    result = convert(args)
    assert result.is_file()
    # A valid DOCX is a ZIP file containing word/document.xml
    assert zipfile.is_zipfile(result)
    with zipfile.ZipFile(result) as zf:
        assert "word/document.xml" in zf.namelist()


def test_pandoc_smoke_without_bibliography(tmp_path, real_pandoc, monkeypatch):
    """End-to-end test with real Pandoc for a document with no citations or
    bibliography, proving layout_markers.lua alone restores page breaks."""
    monkeypatch.chdir(tmp_path)

    tex = tmp_path / "smoke_no_bib.tex"
    tex.write_text(
        "\\documentclass{article}\n"
        "\\begin{document}\n"
        "First page.\n"
        "\\clearpage\n"
        "Second page.\n"
        "\\clearpage\n"
        "Third page.\n"
        "\\end{document}\n",
        encoding="utf-8",
    )

    skill_dir = _SKILL_DIR
    ref_docx = skill_dir / "references" / "template" / "pnas.docx"
    if not ref_docx.is_file():
        pytest.skip("Bundled assets not found")

    output = tmp_path / "smoke_no_bib.docx"
    args = argparse.Namespace(
        tex_path=tex,
        bib_path=None,
        output_path=output,
        reference_docx_path=ref_docx,
        csl_path=None,
        citation_links_filter_path=None,
        pandoc_path=real_pandoc,
    )
    result = convert(args)
    assert result.is_file()
    assert zipfile.is_zipfile(result)
    with zipfile.ZipFile(result) as zf:
        assert "word/document.xml" in zf.namelist()
        document_xml = zf.read("word/document.xml").decode("utf-8")
    assert 'w:br w:type="page"' in document_xml
