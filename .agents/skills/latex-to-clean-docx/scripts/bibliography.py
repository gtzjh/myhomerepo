"""参考文献模式检测与预处理：判断文档是否需要处理引用与参考文献列表，并据此生成 Pandoc 相关参数。"""

from __future__ import annotations

import re
from pathlib import Path

from utils import fail

PRINT_BIBLIOGRAPHY_PATTERN = re.compile(
    r"\\printbibliography\s*\[\s*heading\s*=\s*none\s*\]"
)
ANY_PRINT_BIBLIOGRAPHY_PATTERN = re.compile(r"\\printbibliography(?:\s*\[[^\]]*\])?")
CITE_COMMAND_PATTERN = re.compile(r"\\[A-Za-z]*[Cc]ite[A-Za-z*]*")
BIBLATEX_PACKAGE_PATTERN = re.compile(
    r"(?m)^\s*\\usepackage(?:\s*\[[^\]]*\])?\s*\{biblatex\}\s*\r?\n?"
)
ADDBIBRESOURCE_PATTERN = re.compile(
    r"(?m)^\s*\\addbibresource(?:\s*\[[^\]]*\])?\s*\{[^}]+\}\s*\r?\n?"
)


def _strip_comment_content(source_text: str) -> str:
    """Remove unescaped ``%`` comment content before counting commands.

    Follows the same escaped-percent convention used by
    ``replace_latex_layout_commands`` in latex_preprocess.py: a ``%``
    preceded by an odd number of backslashes is an escaped literal percent,
    not a comment marker.
    """
    output: list[str] = []
    index = 0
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
                    break
                output.append("\n")
                index = newline + 1
                continue
        output.append(character)
        index += 1
    return "".join(output)


def detect_bibliography_mode(tex_path: Path) -> bool:
    """Decide whether a manuscript uses a bibliography.

    Flattens ``\\input``/``\\include`` first because citations may live in a
    separate file.  ``flatten_latex_inputs`` is imported here, rather than at
    module scope, because latex_preprocess.py imports ``preprocess_bibliography``
    from this module; a top-level import in both directions would be circular.
    """
    from latex_preprocess import flatten_latex_inputs

    source_text = flatten_latex_inputs(
        tex_path.read_text(encoding="utf-8"), tex_path.parent
    )
    searchable_text = _strip_comment_content(source_text)

    has_citations = bool(CITE_COMMAND_PATTERN.search(searchable_text))
    supported_bibliographies = PRINT_BIBLIOGRAPHY_PATTERN.findall(searchable_text)
    all_bibliographies = ANY_PRINT_BIBLIOGRAPHY_PATTERN.findall(searchable_text)
    has_printbibliography = bool(all_bibliographies)

    if has_citations and has_printbibliography:
        if len(supported_bibliographies) != 1 or len(all_bibliographies) != 1:
            fail(
                "Expected exactly one \\printbibliography[heading=none] command; "
                f"found {len(supported_bibliographies)} supported command(s) and "
                f"{len(all_bibliographies)} total \\printbibliography command(s)."
            )
        return True

    if not has_citations and not has_printbibliography:
        return False

    if has_citations:
        fail(
            "Found citation command(s) (e.g. \\cite) but no \\printbibliography "
            "command. Add \\printbibliography[heading=none], or remove the "
            "citations if this document has no bibliography."
        )
    fail(
        "Found a \\printbibliography command but no citation command (e.g. "
        "\\cite). Add citations, or remove \\printbibliography if this "
        "document has no bibliography."
    )
    raise AssertionError("unreachable")  # fail() always raises


def preprocess_bibliography(export_text: str, with_bibliography: bool) -> str:
    """Strip biblatex setup and, when needed, rewrite the print command.

    ``detect_bibliography_mode`` has already validated the document; this
    function does not re-validate.
    """
    export_text = BIBLATEX_PACKAGE_PATTERN.sub("", export_text)
    export_text = ADDBIBRESOURCE_PATTERN.sub("", export_text)
    if with_bibliography:
        export_text = PRINT_BIBLIOGRAPHY_PATTERN.sub(
            r"\\printbibliography", export_text, count=1
        )
    return export_text


def pandoc_citation_arguments(
    bib_path: Path, csl_path: Path, citation_filter: Path, with_bibliography: bool
) -> list[str]:
    """Build the Pandoc CLI arguments needed for citation processing."""
    if not with_bibliography:
        return []
    return [
        "--bibliography",
        str(bib_path),
        "--citeproc",
        "--csl",
        str(csl_path),
        "--lua-filter",
        str(citation_filter),
    ]
