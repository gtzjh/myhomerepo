"""convert 模块的单元测试。"""

from __future__ import annotations

import argparse
import subprocess
from unittest.mock import patch

import pytest


def _make_convert_fixtures(tmp_path):
    """Set up the minimal file tree required by convert()."""
    tex = tmp_path / "doc.tex"
    tex.write_text(
        "\\documentclass{article}\n\\begin{document}\n"
        "Hello.\n\\printbibliography[heading=none]\n\\end{document}\n",
        encoding="utf-8",
    )
    bib = tmp_path / "doc.bib"
    bib.write_text(
        "@article{k,\n  author={A},\n  year={2020},\n  title={T}\n}\n",
        encoding="utf-8",
    )
    ref_docx = tmp_path / "reference.docx"
    ref_docx.write_bytes(b"PK")
    csl = tmp_path / "style.csl"
    csl.write_text("<style/>", encoding="utf-8")
    lua = tmp_path / "filter.lua"
    lua.write_text("return {}", encoding="utf-8")
    # Create a fake pandoc executable
    fake_pandoc = tmp_path / "pandoc.exe"
    fake_pandoc.write_bytes(b"fake")
    fake_pandoc.chmod(0o755)
    args = argparse.Namespace(
        tex_path=tex,
        bib_path=bib,
        output_path=tmp_path / "doc.docx",
        reference_docx_path=ref_docx,
        csl_path=csl,
        citation_links_filter_path=lua,
        pandoc_path=str(fake_pandoc),
    )
    return args


class TestConvert:
    @pytest.fixture(autouse=True)
    def _patch_dependencies(self):
        with patch("convert.prepare_export"), patch("convert.build_citation_sort_map"):
            yield

    def test_successful_conversion(self, tmp_path, monkeypatch):
        monkeypatch.chdir(tmp_path)
        args = _make_convert_fixtures(tmp_path)

        def fake_run(command, **kwargs):
            # Simulate Pandoc producing output
            temp_root = tmp_path / ".latex-to-clean-docx"
            generated = temp_root / "generated.docx"
            generated.write_bytes(b"DOCX content")
            return subprocess.CompletedProcess(command, 0)

        # Import here after patching
        from convert import convert

        with patch("subprocess.run", side_effect=fake_run) as mock_run, patch("convert.inspect_docx") as mock_inspect:
            result = convert(args)
            mock_inspect.assert_called_once_with(tmp_path / ".latex-to-clean-docx" / "generated.docx")
            assert result == args.output_path.expanduser().resolve()
            assert result.is_file()
            # Temp dir should be cleaned up
            assert not (tmp_path / ".latex-to-clean-docx").exists()
            # Verify Pandoc was called with expected arguments
            call_args = mock_run.call_args
            cmd = call_args[0][0]
            assert "--from" in cmd
            assert "latex" in cmd
            assert "--citeproc" in cmd
            assert "--bibliography" in cmd
            # Verify env vars
            env = call_args[1].get("env", {})
            assert "LATEX_DOCX_CITATION_SORT_KEYS" in env

    def test_pandoc_failure_raises(self, tmp_path, monkeypatch):
        monkeypatch.chdir(tmp_path)
        args = _make_convert_fixtures(tmp_path)

        def fake_run(command, **kwargs):
            return subprocess.CompletedProcess(command, 1)

        from convert import convert

        with patch("subprocess.run", side_effect=fake_run):
            with pytest.raises(RuntimeError, match="Pandoc failed"):
                convert(args)
            # Temp dir should be retained on failure
            assert (tmp_path / ".latex-to-clean-docx").exists()

    def test_missing_generated_docx_raises(self, tmp_path, monkeypatch):
        monkeypatch.chdir(tmp_path)
        args = _make_convert_fixtures(tmp_path)

        def fake_run(command, **kwargs):
            # Pandoc succeeds but does not write the output file
            return subprocess.CompletedProcess(command, 0)

        from convert import convert

        with patch("subprocess.run", side_effect=fake_run):
            with pytest.raises(RuntimeError, match="Missing"):
                convert(args)
            # Temp dir retained
            assert (tmp_path / ".latex-to-clean-docx").exists()

    def test_bad_output_extension_fails(self, tmp_path, monkeypatch):
        monkeypatch.chdir(tmp_path)
        args = _make_convert_fixtures(tmp_path)
        args.output_path = tmp_path / "doc.pdf"

        from convert import convert

        with pytest.raises(RuntimeError, match=".docx"):
            convert(args)

    def test_output_inside_temp_dir_fails(self, tmp_path, monkeypatch):
        monkeypatch.chdir(tmp_path)
        args = _make_convert_fixtures(tmp_path)
        # Pre-create the temp directory so the "parent exists" check passes
        # and the "output inside temp dir" check fires.
        (tmp_path / ".latex-to-clean-docx").mkdir(exist_ok=True)
        args.output_path = tmp_path / ".latex-to-clean-docx" / "doc.docx"

        from convert import convert

        with pytest.raises(RuntimeError, match="outside the temporary"):
            convert(args)
