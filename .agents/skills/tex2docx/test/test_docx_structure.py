"""Check real Pandoc output with small, generic documents."""

import argparse
import base64
import io
import hashlib
import json
from pathlib import Path
import shutil
import subprocess
import xml.etree.ElementTree as ET
from zipfile import ZipFile

import pytest

from convert import convert, inspect_docx


SKILL = Path(__file__).resolve().parents[1]
NS = {"w": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
      "m": "http://schemas.openxmlformats.org/officeDocument/2006/math"}
PNG = "iVBORw0KGgoAAAANSUhEUgAAAAEAAAABCAQAAAC1HAwCAAAAC0lEQVR42mP8/x8AAwMCAO+jRZkAAAAASUVORK5CYII="


@pytest.fixture
def pandoc():
    executable = shutil.which("pandoc")
    if executable is None:
        pytest.skip("Pandoc is not installed")
    return executable


def export(pandoc, text, source="latex", target="docx", filtered=True):
    command = [pandoc, "-f", source, "-t", target, "-o", "-"]
    if filtered:
        command += ["--lua-filter", str(SKILL / "scripts/citation_links.lua")]
    data = subprocess.check_output(command, input=text.encode())
    if target == "docx":
        return ET.fromstring(ZipFile(io.BytesIO(data)).read("word/document.xml"))
    return data.decode()


def assert_links_resolve(root):
    names = [node.get(f"{{{NS['w']}}}name") for node in root.findall(".//w:bookmarkStart", NS)]
    links = [node.get(f"{{{NS['w']}}}anchor") for node in root.findall(".//w:hyperlink", NS)]
    assert links
    assert all(anchor in names for anchor in links if anchor)
    assert len(names) == len(set(names))


@pytest.mark.parametrize("appendix", [False, True])
def test_bibliography_position(tmp_path, monkeypatch, pandoc, appendix):
    monkeypatch.chdir(tmp_path)
    tex = tmp_path / "sample.tex"
    tex.write_text(r"\documentclass{article}\begin{document}"
                   r"Body \cite{sample}.\section*{References}"
                   r"\printbibliography[heading=none]"
                   + (r"\section*{Appendix}Final appendix text." if appendix else "")
                   + r"\end{document}")
    bib = tmp_path / "sample.bib"
    bib.write_text("@article{sample,author={Doe, Jane},title={Unique reference title},"
                   "journal={Example Journal},year={2024},volume={1},pages={1--2}}")
    result = convert(argparse.Namespace(
        tex_path=tex, bib_path=bib, output_path=tmp_path / "sample.docx",
        reference_docx_path=SKILL / "assets/template/pnas.docx",
        csl_path=SKILL / "assets/csl/pnas.csl",
        citation_links_filter_path=SKILL / "scripts/citation_links.lua", pandoc_path=pandoc))
    root = ET.fromstring(ZipFile(result).read("word/document.xml"))
    text = "".join(node.text or "" for node in root.findall(".//w:t", NS))
    assert text.index("References") < text.index("Unique reference title")
    if appendix:
        assert text.index("Unique reference title") < text.index("Appendix")
    assert_links_resolve(root)


@pytest.mark.parametrize("kind", ["caption", "manual", "multiple", "long", "child"])
def test_figure_targets(tmp_path, pandoc, kind):
    image = tmp_path / "pixel.png"
    image.write_bytes(base64.b64decode(PNG))
    label = "fig:" + ("longidentifier" * 6 if kind == "long" else "sample")
    graphics = rf"\includegraphics{{{image}}}"
    text = rf"See \ref{{{label}}}.\begin{{figure}}" + graphics
    if kind == "multiple":
        text += graphics
    text += (r"\caption{Sample caption}" if kind == "caption" else r"\refstepcounter{figure}")
    text += rf"\label{{{label}}}\end{{figure}}"
    ast = json.loads(export(pandoc, text, target="json", filtered=False))
    if kind == "child":
        figure = next(block for block in ast["blocks"] if block["t"] == "Figure")
        figure["c"][2][0]["c"][0]["c"][0][0] = label
    root = export(pandoc, json.dumps(ast), source="json")
    assert_links_resolve(root)
    assert len(root.findall(".//w:drawing", NS)) == (2 if kind == "multiple" else 1)
    if kind != "multiple":
        assert not root.findall(".//w:tbl", NS)
    if kind == "caption":
        assert "Sample caption" in "".join(node.text or "" for node in root.findall(".//w:t", NS))


@pytest.mark.parametrize("text,script,value", [
    (r"CO$_2$", "subscript", "2"),
    (r"H$_2$O", "subscript", "2"),
    (r"m$^{2}$", "superscript", "2"),
    (r"Fe$^{+3}$", "superscript", "+3"),
    (r"ion$_{-12}$", "subscript", "−12"),
    (r"\textbf{CO}$_2$", "subscript", "2"),
    (r"\emph{m}$^2$", "superscript", "2"),
])
def test_text_scripts(pandoc, text, script, value):
    root = export(pandoc, text)
    assert not root.findall(".//m:oMath", NS)
    runs = [run for run in root.findall(".//w:r", NS)
            if any(node.get(f"{{{NS['w']}}}val") == script
                   for node in run.findall("w:rPr/w:vertAlign", NS))]
    assert any("".join(node.text or "" for node in run.findall("w:t", NS)) == value for run in runs)
    if r"\textbf" in text:
        assert root.findall(".//w:b", NS)
    if r"\emph" in text:
        assert root.findall(".//w:i", NS)


@pytest.mark.parametrize("text", [
    r"$x_2$", r"$x_2+y^2$", r"${}^{14}C$", r"C${}_2$",
    r"CO $_2$", r"CO,$ _2$", r"碳$_2$", r"C$_2^3$", r"C\[_2\]",
])
def test_full_math_and_explicit_empty_base_preserved(pandoc, text):
    root = export(pandoc, text)
    original = export(pandoc, text, filtered=False)
    math = root.findall(".//m:oMath", NS)
    assert math
    assert [ET.tostring(node) for node in math] == [
        ET.tostring(node) for node in original.findall(".//m:oMath", NS)]


def test_non_docx_keeps_math_and_figure_ast(tmp_path, pandoc):
    image = tmp_path / "pixel.png"
    image.write_bytes(base64.b64decode(PNG))
    text = (r"CO$_2$" + rf"\begin{{figure}}\includegraphics{{{image}}}"
            r"\refstepcounter{figure}\label{fig:sample}\end{figure}")
    before = json.loads(export(pandoc, text, target="json", filtered=False))
    after = json.loads(export(pandoc, text, target="json"))
    assert after == before


def test_inspection_reports_issues_without_changing_bytes(tmp_path, capsys):
    path = tmp_path / "inspection.docx"
    xml = (f'<w:document xmlns:w="{NS["w"]}" xmlns:m="{NS["m"]}"><w:body>'
           '<w:p><w:bookmarkStart w:id="1" w:name="repeated"/>'
           '<w:bookmarkStart w:id="2" w:name="repeated"/>'
           '<w:bookmarkStart w:id="3" w:name="latexdocx__sample"/>'
           '<w:hyperlink w:anchor="missing"/>'
           '<m:oMath><m:sSub><m:e/><m:sub><m:r><m:t>2</m:t></m:r></m:sub>'
           '</m:sSub></m:oMath></w:p></w:body></w:document>')
    with ZipFile(path, "w") as archive:
        archive.writestr("word/document.xml", xml)
    before = hashlib.sha256(path.read_bytes()).digest()
    inspect_docx(path)
    output = capsys.readouterr().out
    assert "no bookmark target: missing" in output
    assert "Duplicate bookmark target: repeated" in output
    assert "Unconsumed export marker: latexdocx__sample" in output
    assert "1 math script(s) with empty bases" in output
    assert hashlib.sha256(path.read_bytes()).digest() == before


def test_inspection_resolves_cross_part_links(tmp_path, capsys):
    path = tmp_path / "footnotes.docx"
    with ZipFile(path, "w") as archive:
        archive.writestr("word/document.xml", (
            f'<w:document xmlns:w="{NS["w"]}"><w:body><w:p>'
            '<w:bookmarkStart w:id="1" w:name="body_target"/>'
            '<w:hyperlink w:anchor="note_target"/>'
            '</w:p></w:body></w:document>'))
        archive.writestr("word/footnotes.xml", (
            f'<w:footnotes xmlns:w="{NS["w"]}"><w:footnote w:id="1"><w:p>'
            '<w:bookmarkStart w:id="2" w:name="note_target"/>'
            '<w:hyperlink w:anchor="body_target"/>'
            '<w:hyperlink w:anchor="missing_note_target"/>'
            '</w:p></w:footnote></w:footnotes>'))
    before = path.read_bytes()
    inspect_docx(path)
    output = capsys.readouterr().out
    assert "no bookmark target: missing_note_target" in output
    assert "no bookmark target: body_target" not in output
    assert "no bookmark target: note_target" not in output
    assert path.read_bytes() == before
