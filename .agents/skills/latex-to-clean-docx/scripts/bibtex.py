"""BibTeX 解析与引文排序：解析 .bib 文件条目，生成按作者、年份、标题排列的引文排序键。"""

from __future__ import annotations

import re
from pathlib import Path

from utils import read_braced_group, read_quoted_group

LATEX_FIELD_PATTERN = re.compile(r"([A-Za-z][A-Za-z0-9_:-]*)\s*=")


def normalize_sort_text(text: str) -> str:
    """Normalize BibTeX text for citation ordering comparisons."""
    return "".join(character for character in text.casefold() if character.isalnum())


def bib_first_author_sort_key(author_field: str) -> str:
    authors = re.split(r"\s+and\s+", author_field.strip(), maxsplit=1)
    if not authors:
        return ""
    first_author = authors[0].strip().strip("{}")
    if "," in first_author:
        surname = first_author.split(",", 1)[0]
    else:
        surname = first_author
    return normalize_sort_text(surname)


def parse_bibtex_fields(entry_body: str) -> dict[str, str]:
    fields: dict[str, str] = {}
    index = 0
    while index < len(entry_body):
        while index < len(entry_body) and entry_body[index] in " \t\r\n,":
            index += 1
        if index >= len(entry_body):
            break
        if entry_body[index] == "%":
            while index < len(entry_body) and entry_body[index] != "\n":
                index += 1
            continue
        match = LATEX_FIELD_PATTERN.match(entry_body, index)
        if match is None:
            index += 1
            continue
        field_name = match.group(1).lower()
        index = match.end()
        while index < len(entry_body) and entry_body[index].isspace():
            index += 1
        if index >= len(entry_body):
            break
        if entry_body[index] == "{":
            field_value, index = read_braced_group(entry_body, index) or ("", index + 1)
        elif entry_body[index] == '"':
            field_value, index = read_quoted_group(entry_body, index) or ("", index + 1)
        else:
            value_start = index
            while index < len(entry_body) and entry_body[index] not in ",\r\n":
                index += 1
            field_value = entry_body[value_start:index].strip()
        fields[field_name] = field_value.strip()
    return fields


def parse_bibtex_entries(bib_path: Path) -> dict[str, dict[str, str]]:
    """Parse a BibTeX file into a minimal field dictionary keyed by entry id."""
    text = bib_path.read_text(encoding="utf-8")
    entries: dict[str, dict[str, str]] = {}
    index = 0
    while True:
        at_index = text.find("@", index)
        if at_index < 0:
            break

        cursor = at_index + 1
        while cursor < len(text) and text[cursor].isalpha():
            cursor += 1
        while cursor < len(text) and text[cursor].isspace():
            cursor += 1
        if cursor >= len(text) or text[cursor] not in "{(":
            index = cursor + 1
            continue

        opening = text[cursor]
        closing = "}" if opening == "{" else ")"
        cursor += 1
        key_start = cursor
        while cursor < len(text) and text[cursor] != ",":
            cursor += 1
        entry_key = text[key_start:cursor].strip()
        if not entry_key:
            index = cursor + 1
            continue
        cursor += 1
        body_start = cursor
        depth = 1
        while cursor < len(text):
            character = text[cursor]
            if character == opening:
                depth += 1
            elif character == closing:
                depth -= 1
                if depth == 0:
                    entry_body = text[body_start:cursor]
                    entries[entry_key] = parse_bibtex_fields(entry_body)
                    index = cursor + 1
                    break
            cursor += 1
        else:
            break
    return entries


def citation_sort_key(entry_key: str, fields: dict[str, str]) -> str:
    author_field = fields.get("author") or fields.get("editor") or ""
    year_field = fields.get("year") or fields.get("date") or ""
    title_field = fields.get("title") or ""
    year_match = re.search(r"\d{4}", year_field)
    if year_match is not None:
        year_key = f"{9999 - int(year_match.group(0)):04d}"
    else:
        year_key = normalize_sort_text(year_field)
    return "|".join(
        [
            bib_first_author_sort_key(author_field) or normalize_sort_text(entry_key),
            year_key,
            normalize_sort_text(title_field),
            normalize_sort_text(entry_key),
        ]
    )


def build_citation_sort_map(bib_path: Path, destination: Path) -> Path:
    """Build a TSV map of BibTeX entry ids to citation sort keys."""
    entries = parse_bibtex_entries(bib_path)
    lines = [
        f"{entry_key}\t{citation_sort_key(entry_key, fields)}"
        for entry_key, fields in sorted(entries.items())
    ]
    destination.write_text("\n".join(lines), encoding="utf-8")
    return destination
