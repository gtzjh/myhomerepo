"""bibliography 模块的单元测试。"""

from __future__ import annotations

import pytest
from bibliography import (
    detect_bibliography_mode,
    pandoc_citation_arguments,
    preprocess_bibliography,
)

# ===========================================================================
# 1. detect_bibliography_mode
# ===========================================================================


class TestDetectBibliographyMode:
    def _write(self, tmp_path, body: str):
        tex = tmp_path / "doc.tex"
        tex.write_text(
            "\\documentclass{article}\n\\begin{document}\n"
            + body
            + "\\end{document}\n",
            encoding="utf-8",
        )
        return tex

    def test_citation_and_printbibliography_true(self, tmp_path):
        tex = self._write(
            tmp_path, "\\cite{a}\n\\printbibliography[heading=none]\n"
        )
        assert detect_bibliography_mode(tex) is True

    def test_neither_false(self, tmp_path):
        tex = self._write(tmp_path, "No bib here.\n")
        assert detect_bibliography_mode(tex) is False

    def test_citations_only_raises(self, tmp_path):
        tex = self._write(tmp_path, "\\cite{a}\n")
        with pytest.raises(RuntimeError, match="printbibliography"):
            detect_bibliography_mode(tex)

    def test_printbibliography_only_raises(self, tmp_path):
        tex = self._write(tmp_path, "\\printbibliography[heading=none]\n")
        with pytest.raises(RuntimeError, match="citation"):
            detect_bibliography_mode(tex)

    def test_duplicate_printbibliography_raises(self, tmp_path):
        tex = self._write(
            tmp_path,
            "\\cite{a}\n"
            "\\printbibliography[heading=none]\n"
            "\\printbibliography[heading=none]\n",
        )
        with pytest.raises(RuntimeError, match="printbibliography"):
            detect_bibliography_mode(tex)

    def test_bare_printbibliography_raises(self, tmp_path):
        tex = self._write(tmp_path, "\\cite{a}\n\\printbibliography\n")
        with pytest.raises(RuntimeError, match="printbibliography"):
            detect_bibliography_mode(tex)

    def test_citation_inside_input_detected(self, tmp_path):
        child = tmp_path / "body.tex"
        child.write_text("\\cite{a}\n", encoding="utf-8")
        tex = self._write(
            tmp_path, "\\input{body}\n\\printbibliography[heading=none]\n"
        )
        assert detect_bibliography_mode(tex) is True

    def test_citation_only_in_comment_not_detected(self, tmp_path):
        tex = self._write(tmp_path, "% \\cite{a} is only a comment\n")
        assert detect_bibliography_mode(tex) is False

    @pytest.mark.parametrize(
        "command",
        [r"\parencite{a}", r"\textcite{a}", r"\nocite{a}", r"\citep{a}", r"\Citep{a}"],
    )
    def test_citation_command_variants_detected(self, tmp_path, command):
        tex = self._write(
            tmp_path, command + "\n\\printbibliography[heading=none]\n"
        )
        assert detect_bibliography_mode(tex) is True

    def test_escaped_percent_before_cite_still_detected(self, tmp_path):
        # \% is an escaped literal percent (odd backslash count), not a
        # comment marker, so the citation right after it must still count.
        tex = self._write(
            tmp_path, "\\% \\cite{a}\n\\printbibliography[heading=none]\n"
        )
        assert detect_bibliography_mode(tex) is True


# ===========================================================================
# 2. preprocess_bibliography
# ===========================================================================


class TestPreprocessBibliography:
    def _source(self) -> str:
        return (
            "\\documentclass{article}\n"
            "\\usepackage[style=apa]{biblatex}\n"
            "\\addbibresource{refs.bib}\n"
            "\\begin{document}\n"
            "Hello \\cite{a}.\n"
            "\\printbibliography[heading=none]\n"
            "\\end{document}\n"
        )

    def test_biblatex_and_addbibresource_stripped_with_bibliography(self):
        result = preprocess_bibliography(self._source(), True)
        assert "biblatex" not in result
        assert "addbibresource" not in result

    def test_biblatex_and_addbibresource_stripped_without_bibliography(self):
        result = preprocess_bibliography(self._source(), False)
        assert "biblatex" not in result
        assert "addbibresource" not in result

    def test_printbibliography_rewritten_with_bibliography(self):
        result = preprocess_bibliography(self._source(), True)
        assert result.count(r"\printbibliography") == 1
        assert r"\printbibliography[heading=none]" not in result

    def test_no_printbibliography_introduced_without_bibliography(self):
        source = (
            "\\documentclass{article}\n\\begin{document}\nNo bib.\n\\end{document}\n"
        )
        result = preprocess_bibliography(source, False)
        assert r"\printbibliography" not in result


# ===========================================================================
# 3. pandoc_citation_arguments
# ===========================================================================


class TestPandocCitationArguments:
    def test_without_bibliography_returns_empty(self, tmp_path):
        result = pandoc_citation_arguments(
            tmp_path / "refs.bib", tmp_path / "style.csl", tmp_path / "filter.lua", False
        )
        assert result == []

    def test_with_bibliography_returns_expected_flags_in_order(self, tmp_path):
        bib_path = tmp_path / "refs.bib"
        csl_path = tmp_path / "style.csl"
        filter_path = tmp_path / "filter.lua"
        result = pandoc_citation_arguments(bib_path, csl_path, filter_path, True)
        assert result == [
            "--bibliography",
            str(bib_path),
            "--citeproc",
            "--csl",
            str(csl_path),
            "--lua-filter",
            str(filter_path),
        ]
        assert "--citeproc" in result
        assert "--bibliography" in result
        assert "--csl" in result
        assert "--lua-filter" in result
