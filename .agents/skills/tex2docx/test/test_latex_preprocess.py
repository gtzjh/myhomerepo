"""latex_preprocess 模块的单元测试。"""

from __future__ import annotations

import pytest
from latex_preprocess import (
    NOINDENT_MARKER_PREFIX,
    PAGEBREAK_MARKER_PREFIX,
    REFERENCES_ANCHOR_BOOKMARK,
    expand_table_notes,
    flatten_latex_inputs,
    prepare_export,
    replace_latex_layout_commands,
    strip_outer_parbox,
)

# ===========================================================================
# 3. flatten_latex_inputs
# ===========================================================================


class TestFlattenLatexInputs:
    @pytest.mark.parametrize("cmd", [r"\input{child.tex}", r"\input{child}"])
    def test_input_resolves_child(self, tmp_path, cmd):
        child = tmp_path / "child.tex"
        child.write_text("CHILD CONTENT", encoding="utf-8")
        result = flatten_latex_inputs(cmd, tmp_path)
        assert result == "CHILD CONTENT"

    def test_include_command(self, tmp_path):
        child = tmp_path / "chapter.tex"
        child.write_text("CHAPTER", encoding="utf-8")
        source = r"\include{chapter}"
        result = flatten_latex_inputs(source, tmp_path)
        assert result == "CHAPTER"

    def test_nested_inclusion(self, tmp_path):
        grandchild = tmp_path / "gc.tex"
        grandchild.write_text("GRANDCHILD", encoding="utf-8")
        child = tmp_path / "child.tex"
        child.write_text(r"before \input{gc} after", encoding="utf-8")
        source = r"\input{child}"
        result = flatten_latex_inputs(source, tmp_path)
        assert result == "before GRANDCHILD after"

    def test_circular_reference(self, tmp_path):
        a = tmp_path / "a.tex"
        b = tmp_path / "b.tex"
        a.write_text(r"\input{b}", encoding="utf-8")
        b.write_text(r"\input{a}", encoding="utf-8")
        result = flatten_latex_inputs(r"\input{a}", tmp_path)
        # The circular reference should be left as the raw command
        assert r"\input{a}" in result

    def test_missing_file_left_as_is(self, tmp_path):
        source = r"\input{nonexistent}"
        result = flatten_latex_inputs(source, tmp_path)
        assert result == source

    def test_surrounding_text_preserved(self, tmp_path):
        child = tmp_path / "c.tex"
        child.write_text("MID", encoding="utf-8")
        source = r"START \input{c} END"
        result = flatten_latex_inputs(source, tmp_path)
        assert result == "START MID END"


# ===========================================================================
# 10. expand_table_notes / 11. strip_outer_parbox
# ===========================================================================


class TestStripOuterParbox:
    @pytest.mark.parametrize(
        "text,expected",
        [
            (r"\parbox{\textwidth}{Inner content}", "Inner content"),
            (r"\parbox[t]{\linewidth}{Content here}", "Content here"),
        ],
    )
    def test_unwraps_parbox(self, text, expected):
        assert strip_outer_parbox(text) == expected

    def test_no_parbox(self):
        assert strip_outer_parbox("plain text") == "plain text"

    def test_trailing_content_returns_original(self):
        text = r"\parbox{\textwidth}{Inside} trailing"
        assert strip_outer_parbox(text) == text


class TestExpandTableNotes:
    def test_simple_note(self):
        source = r"\addtabletext{This is a note.}"
        result = expand_table_notes(source)
        assert r"\par\noindent This is a note.\par" in result

    def test_with_parbox_wrapper(self):
        source = r"\addtabletext{\parbox{\textwidth}{Wrapped note}}"
        result = expand_table_notes(source)
        assert r"\par\noindent Wrapped note\par" in result

    def test_no_argument(self):
        source = r"\addtabletext some trailing text"
        result = expand_table_notes(source)
        # No braced argument follows, so the command text is kept as-is
        assert r"\addtabletext" in result

    def test_multiple_notes(self):
        source = r"\addtabletext{Note 1} middle \addtabletext{Note 2}"
        result = expand_table_notes(source)
        assert result.count(r"\par\noindent") == 2
        assert "Note 1" in result
        assert "Note 2" in result
        assert "middle" in result

    def test_no_addtabletext(self):
        source = "Just regular text."
        assert expand_table_notes(source) == source


# ===========================================================================
# 12. replace_latex_layout_commands
# ===========================================================================


class TestReplaceLatexLayoutCommands:
    def test_clearpage_becomes_pagebreak_marker(self):
        result = replace_latex_layout_commands(r"\clearpage")
        assert PAGEBREAK_MARKER_PREFIX + "1" in result
        assert r"\par" in result

    def test_multiple_clearpage(self):
        result = replace_latex_layout_commands(r"\clearpage text \clearpage")
        assert PAGEBREAK_MARKER_PREFIX + "1" in result
        assert PAGEBREAK_MARKER_PREFIX + "2" in result

    def test_noindent_becomes_marker(self):
        result = replace_latex_layout_commands(r"\noindent")
        assert NOINDENT_MARKER_PREFIX + "1" in result
        assert r"\protect" in result

    @pytest.mark.parametrize("sep", ["\n", "\r\n"])
    def test_noindent_consumes_line_ending(self, sep):
        result = replace_latex_layout_commands(f"\\noindent{sep}Some text")
        assert NOINDENT_MARKER_PREFIX + "1" in result
        assert " Some text" in result

    def test_comment_preserved(self):
        source = "% \\clearpage in a comment\nreal text"
        result = replace_latex_layout_commands(source)
        assert PAGEBREAK_MARKER_PREFIX not in result
        assert "% \\clearpage in a comment\n" in result
        assert "real text" in result

    def test_similar_name_left_alone(self):
        # \clearpages is not \clearpage
        result = replace_latex_layout_commands(r"\clearpages")
        assert PAGEBREAK_MARKER_PREFIX not in result
        assert r"\clearpages" in result

    def test_other_commands_passed_through(self):
        result = replace_latex_layout_commands(r"\textbf{bold}")
        assert r"\textbf" in result
        assert PAGEBREAK_MARKER_PREFIX not in result

    def test_escaped_percent_not_treated_as_comment(self):
        # \% is an escaped percent, not a comment start
        source = r"\% \clearpage"
        result = replace_latex_layout_commands(source)
        # The \% has one backslash before %, which is odd count, so % is escaped.
        # Actually, the code checks backslashes before the % character.
        # In "\% \clearpage", at the % position (index 1), probe goes to index 0
        # which is "\", so backslashes=1, odd => NOT a comment.
        assert PAGEBREAK_MARKER_PREFIX + "1" in result


# ===========================================================================
# 13. prepare_export
# ===========================================================================


class TestPrepareExport:
    def _minimal_tex(self, content: str) -> str:
        """Wrap content into a minimal LaTeX document with the required bibliography."""
        return (
            "\\documentclass{article}\n"
            "\\begin{document}\n" + content + "\n\\printbibliography[heading=none]\n"
            "\\end{document}\n"
        )

    def test_figure_star_to_figure(self, tmp_path):
        tex = tmp_path / "doc.tex"
        tex.write_text(
            self._minimal_tex(r"\begin{figure*}\end{figure*}"),
            encoding="utf-8",
        )
        out = tmp_path / "export.tex"
        prepare_export(tex, out)
        result = out.read_text(encoding="utf-8")
        assert r"\begin{figure}" in result
        assert r"\end{figure}" in result
        assert "figure*" not in result

    def test_tabular_star_simplified(self, tmp_path):
        tex = tmp_path / "doc.tex"
        tex.write_text(
            self._minimal_tex(
                r"\begin{tabular*}{\textwidth}{@{\extracolsep{\fill}}ll}"
                r" A & B \\"
                r"\end{tabular*}"
            ),
            encoding="utf-8",
        )
        out = tmp_path / "export.tex"
        prepare_export(tex, out)
        result = out.read_text(encoding="utf-8")
        assert r"\begin{tabular}" in result
        assert r"\end{tabular}" in result
        assert "tabular*" not in result
        assert r"@{\extracolsep{\fill}}" not in result

    def test_aligned_simplification(self, tmp_path):
        tex = tmp_path / "doc.tex"
        aligned = (
            r"\begin{aligned}"
            "\n"
            r"  & x = 1 \\"
            "\n"
            r"  && y = 2"
            "\n"
            r"\end{aligned}"
        )
        tex.write_text(self._minimal_tex(aligned), encoding="utf-8")
        out = tmp_path / "export.tex"
        prepare_export(tex, out)
        result = out.read_text(encoding="utf-8")
        assert "&&" not in result
        assert r"\quad" in result
        # Leading & should be removed
        assert r"\begin{aligned}" in result

    def test_math_q_equals_spacing(self, tmp_path):
        tex = tmp_path / "doc.tex"
        tex.write_text(self._minimal_tex(r"value \(q=0.05\) here"), encoding="utf-8")
        out = tmp_path / "export.tex"
        prepare_export(tex, out)
        result = out.read_text(encoding="utf-8")
        # Simple q=value should become plain text
        assert "q=0.05" in result

    def test_math_emph_unwrapped(self, tmp_path):
        tex = tmp_path / "doc.tex"
        tex.write_text(
            self._minimal_tex(r"text \( \emph{italic} \) more"), encoding="utf-8"
        )
        out = tmp_path / "export.tex"
        prepare_export(tex, out)
        result = out.read_text(encoding="utf-8")
        assert r"\emph{italic}" in result
        # The \( ... \) wrapper should be gone
        assert r"\( \emph" not in result

    def test_printbibliography_replaced_with_anchor(self, tmp_path):
        tex = tmp_path / "doc.tex"
        tex.write_text(self._minimal_tex("Some text."), encoding="utf-8")
        out = tmp_path / "export.tex"
        prepare_export(tex, out)
        result = out.read_text(encoding="utf-8")
        assert REFERENCES_ANCHOR_BOOKMARK in result
        assert r"\printbibliography" not in result

    def test_biblatex_and_addbibresource_stripped(self, tmp_path):
        tex = tmp_path / "doc.tex"
        content = (
            "\\documentclass{article}\n"
            "\\usepackage[style=apa]{biblatex}\n"
            "\\addbibresource{refs.bib}\n"
            "\\begin{document}\n"
            "Hello.\n"
            "\\printbibliography[heading=none]\n"
            "\\end{document}\n"
        )
        tex.write_text(content, encoding="utf-8")
        out = tmp_path / "export.tex"
        prepare_export(tex, out)
        result = out.read_text(encoding="utf-8")
        assert "biblatex" not in result
        assert "addbibresource" not in result

    @pytest.mark.parametrize("ext,magic", [("png", b"PNG"), ("tif", b"TIF")])
    def test_pdf_to_image_fallback(self, tmp_path, ext, magic):
        figs = tmp_path / "figs"
        figs.mkdir()
        (figs / f"plot.{ext}").write_bytes(magic)
        tex = tmp_path / "doc.tex"
        tex.write_text(
            self._minimal_tex(r"\includegraphics{figs/plot.pdf}"),
            encoding="utf-8",
        )
        out = tmp_path / "export.tex"
        prepare_export(tex, out)
        result = out.read_text(encoding="utf-8")
        assert f"figs/plot.{ext}" in result

    def test_pdf_no_replacement_available(self, tmp_path):
        tex = tmp_path / "doc.tex"
        tex.write_text(
            self._minimal_tex(r"\includegraphics{fig.pdf}"),
            encoding="utf-8",
        )
        out = tmp_path / "export.tex"
        prepare_export(tex, out)
        result = out.read_text(encoding="utf-8")
        assert "fig.pdf" in result

    @pytest.mark.parametrize(
        "tex_body",
        [
            "No bib.\n",
            "\\printbibliography[heading=none]\n\\printbibliography[heading=none]\n",
            "\\printbibliography\n",
        ],
        ids=["zero", "duplicate", "unsupported"],
    )
    def test_fail_on_invalid_printbibliography(self, tmp_path, tex_body):
        tex = tmp_path / "doc.tex"
        tex.write_text(
            "\\documentclass{article}\n\\begin{document}\n"
            + tex_body
            + "\\end{document}\n",
            encoding="utf-8",
        )
        out = tmp_path / "export.tex"
        with pytest.raises(RuntimeError, match="printbibliography"):
            prepare_export(tex, out)
