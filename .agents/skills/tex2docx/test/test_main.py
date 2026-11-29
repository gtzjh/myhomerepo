"""main 模块的端到端冒烟测试。"""

from __future__ import annotations

import argparse
import pathlib
import re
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
    ref_docx = skill_dir / "assets" / "template" / "pnas.docx"
    csl = skill_dir / "assets" / "csl" / "pnas.csl"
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


def test_pandoc_numeric_range_citation_links(tmp_path, real_pandoc, monkeypatch):
    """A collapsed numeric range like (1-4) links only its endpoints."""
    monkeypatch.chdir(tmp_path)

    tex = tmp_path / "range.tex"
    tex.write_text(
        "\\documentclass{article}\n"
        "\\begin{document}\n"
        "See refs \\cite{keyone,keytwo,keythree,keyfour}.\n"
        "\\printbibliography[heading=none]\n"
        "\\end{document}\n",
        encoding="utf-8",
    )
    bib = tmp_path / "range.bib"
    bib.write_text(
        "@article{keyone,\n"
        "  author = {Author, A},\n"
        "  title = {Title One},\n"
        "  journal = {J},\n"
        "  year = {2020},\n"
        "  volume = {1},\n"
        "  pages = {1--2}\n"
        "}\n"
        "@article{keytwo,\n"
        "  author = {Author, B},\n"
        "  title = {Title Two},\n"
        "  journal = {J},\n"
        "  year = {2021},\n"
        "  volume = {1},\n"
        "  pages = {1--2}\n"
        "}\n"
        "@article{keythree,\n"
        "  author = {Author, C},\n"
        "  title = {Title Three},\n"
        "  journal = {J},\n"
        "  year = {2022},\n"
        "  volume = {1},\n"
        "  pages = {1--2}\n"
        "}\n"
        "@article{keyfour,\n"
        "  author = {Author, D},\n"
        "  title = {Title Four},\n"
        "  journal = {J},\n"
        "  year = {2023},\n"
        "  volume = {1},\n"
        "  pages = {1--2}\n"
        "}\n",
        encoding="utf-8",
    )

    # Use the bundled assets
    skill_dir = _SKILL_DIR
    ref_docx = skill_dir / "assets" / "template" / "pnas.docx"
    csl = skill_dir / "assets" / "csl" / "pnas.csl"
    lua = _SCRIPTS_DIR / "citation_links.lua"

    if not ref_docx.is_file() or not csl.is_file() or not lua.is_file():
        pytest.skip("Bundled assets not found")

    output = tmp_path / "range.docx"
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

    with zipfile.ZipFile(result) as zf:
        document_xml = zf.read("word/document.xml").decode("utf-8")

    # Reassemble the visible run text (in document order) so the dash check
    # is not defeated by the hyperlink markup splitting "1", the dash, and
    # "4" across separate <w:t> elements.
    citation_text = "".join(re.findall(r"<w:t[^>]*>(.*?)</w:t>", document_xml))
    citation_clause = citation_text.split("See refs", 1)[1][:20]

    # citeproc collapses four consecutive numbers into a dash-joined range
    # (e.g. "1-4") rather than listing them one by one (e.g. "1, 2, 3, 4").
    assert re.search(r"1[^0-9,]*4", citation_clause)
    assert "1, 2, 3, 4" not in citation_clause
    assert 'w:anchor="ref-keyone"' in document_xml
    assert 'w:anchor="ref-keyfour"' in document_xml
    assert 'w:anchor="ref-keytwo"' not in document_xml
    assert 'w:anchor="ref-keythree"' not in document_xml
