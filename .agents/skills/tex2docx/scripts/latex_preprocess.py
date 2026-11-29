"""LaTeX 预处理：展开 \\input/\\include 引用、替换布局命令、处理表格注释、准备导出用临时文本。"""

from __future__ import annotations

import re
from pathlib import Path

from utils import fail, log, read_braced_group

WORD_FRIENDLY_IMAGE_EXTENSIONS = (".png", ".tif")
# citeproc fills a Div named "refs" at its source position.
REFERENCES_ANCHOR_BOOKMARK = "refs"
PAGEBREAK_MARKER_PREFIX = "latexdocx__pagebreak_"
NOINDENT_MARKER_PREFIX = "latexdocx__noindent_"
PRINT_BIBLIOGRAPHY_PATTERN = re.compile(
    r"\\printbibliography\s*\[\s*heading\s*=\s*none\s*\]"
)
ANY_PRINT_BIBLIOGRAPHY_PATTERN = re.compile(r"\\printbibliography(?:\s*\[[^\]]*\])?")
LATEX_INPUT_PATTERN = re.compile(r"\\(?:input|include)\s*\{([^{}]+)\}")


def flatten_latex_inputs(
    source_text: str, base_dir: Path, seen_paths: set[Path] | None = None
) -> str:
    r"""Recursively inline simple LaTeX `\input` and `\include` commands."""
    active_paths = seen_paths if seen_paths is not None else set()

    def replace_input(match: re.Match[str]) -> str:
        relative_target = match.group(1).strip()
        candidate = (
            relative_target
            if relative_target.endswith(".tex")
            else f"{relative_target}.tex"
        )
        target_path = (base_dir / candidate).expanduser().resolve()
        if target_path in active_paths or not target_path.is_file():
            return match.group(0)

        active_paths.add(target_path)
        try:
            nested_source = target_path.read_text(encoding="utf-8")
            return flatten_latex_inputs(nested_source, target_path.parent, active_paths)
        finally:
            active_paths.remove(target_path)

    return LATEX_INPUT_PATTERN.sub(replace_input, source_text)


def strip_outer_parbox(text: str) -> str:
    """Remove a LaTeX-only outer parbox wrapper from a table note."""
    match = re.match(r"^\\parbox\s*(?:\[[^\[\]]*\])?\s*", text)
    if not match:
        return text
    width = read_braced_group(text, match.end(), honor_escapes=True)
    if width is None:
        return text
    content = read_braced_group(text, width[1], honor_escapes=True)
    if content is None or text[content[1] :].strip():
        return text
    return content[0].strip()


def expand_table_notes(source_text: str) -> str:
    """Expand addtabletext into a Pandoc-visible paragraph in the export copy."""
    output: list[str] = []
    cursor = 0
    command = r"\addtabletext"
    while True:
        command_index = source_text.find(command, cursor)
        if command_index < 0:
            output.append(source_text[cursor:])
            break
        output.append(source_text[cursor:command_index])
        index = command_index + len(command)
        while index < len(source_text) and source_text[index].isspace():
            index += 1
        argument = read_braced_group(source_text, index, honor_escapes=True)
        if argument is None:
            output.append(source_text[command_index:index])
            cursor = index
            continue
        note = strip_outer_parbox(argument[0]).strip()
        output.append("\\par\\noindent " + note + "\\par")
        cursor = argument[1]
    return "".join(output)


def replace_latex_layout_commands(source_text: str) -> str:
    """Mark active exact LaTeX layout commands without touching comments/macros.

    Pandoc drops both commands.  The markers exist only in the temporary export
    copy and are consumed by citation_links.lua while Pandoc writes DOCX.
    """
    output: list[str] = []
    index = 0
    page_breaks = 0
    noindents = 0
    while index < len(source_text):
        character = source_text[index]
        if character == "%":
            backslashes = 0
            probe = index - 1
            while probe >= 0 and source_text[probe] == "\\":
                backslashes += 1
                probe -= 1
            if backslashes % 2 == 0:
                newline = source_text.find("\n", index)
                if newline < 0:
                    output.append(source_text[index:])
                    break
                output.append(source_text[index : newline + 1])
                index = newline + 1
                continue
        if character != "\\":
            output.append(character)
            index += 1
            continue
        match = re.match(r"\\([A-Za-z@]+)", source_text[index:])
        if match is None:
            output.append(character)
            index += 1
            continue
        command = match.group(1)
        command_end = index + len(match.group(0))
        if command == "clearpage":
            page_breaks += 1
            output.append(
                rf"\par\hypertarget{{{PAGEBREAK_MARKER_PREFIX}{page_breaks}}}{{}}\par"
            )
            index = command_end
            continue
        if command == "noindent":
            noindents += 1
            # \protect makes Pandoc retain an inline Span.  A bare
            # \hypertarget at a paragraph boundary is parsed as an empty Div.
            output.append(
                rf"\protect\hypertarget{{{NOINDENT_MARKER_PREFIX}{noindents}}}{{}}"
            )
            index = command_end
            # A source newline after \noindent is TeX whitespace, not a new
            # paragraph.  Keep the marker in the same Pandoc paragraph.
            if index < len(source_text) and source_text[index] == "\r":
                index += 1
            if index < len(source_text) and source_text[index] == "\n":
                output.append(" ")
                index += 1
            continue
        output.append(source_text[index:command_end])
        index = command_end
    return "".join(output)


def prepare_export(tex_path: Path, export_tex_path: Path) -> None:
    source_text = flatten_latex_inputs(
        tex_path.read_text(encoding="utf-8"), tex_path.parent
    )
    # Pandoc's LaTeX reader treats ``figure*`` as a generic div and drops its
    # caption and identifier.  Convert only the temporary DOCX export copy so
    # the source keeps its full-width LaTeX figures.
    export_text = re.sub(r"\\begin\{figure\*\}", r"\\begin{figure}", source_text)
    export_text = re.sub(r"\\end\{figure\*\}", r"\\end{figure}", export_text)
    export_text = replace_latex_layout_commands(export_text)
    export_text = expand_table_notes(export_text)
    export_text = re.sub(
        r"(?m)^\s*\\usepackage(?:\s*\[[^\]]*\])?\s*\{biblatex\}\s*\r?\n?",
        "",
        export_text,
    )
    export_text = re.sub(
        r"(?m)^\s*\\addbibresource(?:\s*\[[^\]]*\])?\s*\{[^}]+\}\s*\r?\n?",
        "",
        export_text,
    )
    supported_bibliographies = PRINT_BIBLIOGRAPHY_PATTERN.findall(export_text)
    all_bibliographies = ANY_PRINT_BIBLIOGRAPHY_PATTERN.findall(export_text)
    if len(supported_bibliographies) != 1 or len(all_bibliographies) != 1:
        fail(
            "Expected exactly one \\printbibliography[heading=none] command; "
            f"found {len(supported_bibliographies)} supported command(s) and "
            f"{len(all_bibliographies)} total \\printbibliography command(s)."
        )
    export_text = PRINT_BIBLIOGRAPHY_PATTERN.sub(
        rf"\\par\\hypertarget{{{REFERENCES_ANCHOR_BOOKMARK}}}{{}}\\par",
        export_text,
        count=1,
    )
    # Pandoc does not need the stretch-width argument carried by LaTeX's
    # ``tabular*`` environment. Remove it while preserving the column specification.
    export_text = re.sub(
        r"\\begin\{tabular\*\}\s*\{[^{}]*\}\s*\{",
        r"\\begin{tabular}{",
        export_text,
    )
    export_text = export_text.replace(r"\end{tabular*}", r"\end{tabular}")
    # Strip table declaration decorators that Pandoc does not consistently accept.
    export_text = export_text.replace(r"@{\extracolsep{\fill}}", "")
    export_text = export_text.replace(r"@{}", "")
    export_text = re.sub(
        r">\{\\raggedright\\arraybackslash\}",
        "",
        export_text,
    )
    export_text = re.sub(
        r"p\{[0-9.]+\\(?:textwidth|columnwidth)\}",
        "l",
        export_text,
    )

    # Pandoc can expose LaTeX ``aligned`` column markers as red inverted
    # question-mark glyphs in LibreOffice.  Keep the row breaks but express
    # the second aligned column as ordinary math spacing in the export copy.
    def simplify_aligned(match: re.Match[str]) -> str:
        content = match.group(1).replace("&&", r"\quad")
        content = re.sub(r"(?m)^\s*&\s?", "", content)
        return r"\begin{aligned}" + content + r"\end{aligned}"

    export_text = re.sub(
        r"\\begin\{aligned\}(.*?)\\end\{aligned\}",
        simplify_aligned,
        export_text,
        flags=re.DOTALL,
    )
    # LibreOffice can drop an inline OMML expression when a simple ``q=...``
    # expression follows an opening parenthesis with no intervening space.
    # Add harmless TeX spacing in the temporary export copy so the value stays
    # visible in the rendered DOCX; the manuscript source remains untouched.
    export_text = re.sub(r"\\\(q=", r"\\( q=", export_text)
    # If the expression is forced to the next line, LibreOffice may still
    # omit the entire OMML run.  These simple statistics remain fully editable
    # as ordinary text and are safer to export that way than to lose a value.
    export_text = re.sub(
        r"\\\(\s*q=([0-9]+(?:\.[0-9]+)?)\s*\\\)",
        r"q=\1",
        export_text,
    )
    export_text = re.sub(
        r"\\\(\s*\\emph\{([^{}]+)\}\s*\\\)", r"\\emph{\1}", export_text
    )

    article_dir = tex_path.parent
    replacements = 0

    def replace_pdf(match: re.Match[str]) -> str:
        nonlocal replacements
        prefix = match.group("prefix")
        relative_path = match.group("path")
        suffix = match.group("suffix")
        for extension in WORD_FRIENDLY_IMAGE_EXTENSIONS:
            candidate_relative = f"{relative_path}{extension}"
            if (article_dir / candidate_relative).is_file():
                replacements += 1
                log(f"Using Word-friendly image: {candidate_relative}")
                return f"{prefix}{candidate_relative}{suffix}"
        return match.group(0)

    export_text = re.sub(
        r"(?P<prefix>\\includegraphics(?:\s*\[[^\]]*\])?\s*\{)(?P<path>[^{}]+)\.pdf(?P<suffix>\})",
        replace_pdf,
        export_text,
    )
    if replacements:
        log(
            f"Replaced {replacements} PDF figure reference(s) with existing PNG/TIF images for Word compatibility."
        )
    export_tex_path.write_text(export_text, encoding="utf-8")
