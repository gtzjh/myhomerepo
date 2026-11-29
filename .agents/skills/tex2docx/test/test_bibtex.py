"""bibtex 模块的单元测试。"""

from __future__ import annotations

import pytest
from bibtex import (
    bib_first_author_sort_key,
    build_citation_sort_map,
    citation_sort_key,
    normalize_sort_text,
    parse_bibtex_entries,
    parse_bibtex_fields,
)

# ===========================================================================
# 1. normalize_sort_text
# ===========================================================================


class TestNormalizeSortText:
    @pytest.mark.parametrize(
        "text,expected",
        [
            ("Hello World", "helloworld"),
            ("O'Brien-Smith", "obriensmith"),
            ("", ""),
            ("Year 2024", "year2024"),
        ],
        ids=["mixed_case", "non_alphanumeric", "empty", "numbers_kept"],
    )
    def test_normalize(self, text, expected):
        assert normalize_sort_text(text) == expected


# ===========================================================================
# 2. bib_first_author_sort_key
# ===========================================================================


class TestBibFirstAuthorSortKey:
    @pytest.mark.parametrize(
        "author,expected",
        [
            ("Smith, John", "smith"),
            ("John Smith", "johnsmith"),
            ("{van Dyke}, Jan", "vandyke"),
            ("Alpha, A and Beta, B and Gamma, G", "alpha"),
            ("", ""),
        ],
        ids=[
            "last_comma_first",
            "first_last",
            "braces_stripped",
            "multiple_authors",
            "empty",
        ],
    )
    def test_sort_key(self, author, expected):
        assert bib_first_author_sort_key(author) == expected


# ===========================================================================
# 3. parse_bibtex_fields
# ===========================================================================


class TestParseBibtexFields:
    def test_braced_value(self):
        fields = parse_bibtex_fields("  author = {Smith, John},\n  title = {A Title}")
        assert fields["author"] == "Smith, John"
        assert fields["title"] == "A Title"

    def test_quoted_value(self):
        fields = parse_bibtex_fields('  title = "Quoted Title"')
        assert fields["title"] == "Quoted Title"

    def test_bare_value(self):
        fields = parse_bibtex_fields("  year = 2024,\n  volume = 10")
        assert fields["year"] == "2024"
        assert fields["volume"] == "10"

    def test_comment_skipped(self):
        body = "  % this is a comment\n  title = {Real}"
        fields = parse_bibtex_fields(body)
        assert fields["title"] == "Real"
        assert "%" not in fields

    def test_multiple_fields(self):
        body = "author={A}, title={B}, year={2020}, journal={C}"
        fields = parse_bibtex_fields(body)
        assert len(fields) == 4
        assert fields["journal"] == "C"

    def test_empty_body(self):
        assert parse_bibtex_fields("") == {}

    def test_field_name_lowercased(self):
        fields = parse_bibtex_fields("  Author = {Test}")
        assert "author" in fields


# ===========================================================================
# 4. parse_bibtex_entries
# ===========================================================================


class TestParseBibtexEntries:
    def test_multiple_entries(self, tmp_path):
        bib = tmp_path / "test.bib"
        bib.write_text(
            "@article{key1,\n  author = {A},\n  year = {2020}\n}\n"
            "@book{key2,\n  title = {B}\n}\n",
            encoding="utf-8",
        )
        entries = parse_bibtex_entries(bib)
        assert "key1" in entries
        assert "key2" in entries
        assert entries["key1"]["author"] == "A"
        assert entries["key2"]["title"] == "B"

    def test_parenthesized_entry(self, tmp_path):
        bib = tmp_path / "test.bib"
        bib.write_text("@article(paren_key,\n  title = {Parens}\n)\n", encoding="utf-8")
        entries = parse_bibtex_entries(bib)
        assert "paren_key" in entries
        assert entries["paren_key"]["title"] == "Parens"

    def test_empty_key_skipped(self, tmp_path):
        bib = tmp_path / "test.bib"
        bib.write_text("@article{,\n  title = {No Key}\n}\n", encoding="utf-8")
        entries = parse_bibtex_entries(bib)
        assert len(entries) == 0

    def test_empty_file(self, tmp_path):
        bib = tmp_path / "empty.bib"
        bib.write_text("", encoding="utf-8")
        assert parse_bibtex_entries(bib) == {}


# ===========================================================================
# 5. citation_sort_key
# ===========================================================================


class TestCitationSortKey:
    def test_with_author_and_year(self):
        fields = {"author": "Smith, John", "year": "2020", "title": "My Paper"}
        key = citation_sort_key("smith2020", fields)
        parts = key.split("|")
        assert parts[0] == "smith"
        assert parts[1] == f"{9999 - 2020:04d}"
        assert parts[2] == "mypaper"
        assert parts[3] == "smith2020"

    def test_editor_fallback(self):
        fields = {"editor": "Jones, B", "year": "2019", "title": "Ed Book"}
        key = citation_sort_key("jones2019", fields)
        parts = key.split("|")
        assert parts[0] == "jones"

    def test_date_fallback(self):
        fields = {"author": "Lee, C", "date": "2021-03-15", "title": "X"}
        key = citation_sort_key("lee2021", fields)
        parts = key.split("|")
        assert parts[1] == f"{9999 - 2021:04d}"

    def test_no_author_uses_entry_key(self):
        fields = {"year": "2020", "title": "Anonymous"}
        key = citation_sort_key("anon2020", fields)
        parts = key.split("|")
        assert parts[0] == "anon2020"

    def test_no_year(self):
        fields = {"author": "Doe, A", "title": "T"}
        key = citation_sort_key("doe", fields)
        parts = key.split("|")
        # year_key is normalize_sort_text("") == ""
        assert parts[1] == ""


# ===========================================================================
# 6. build_citation_sort_map
# ===========================================================================


class TestBuildCitationSortMap:
    def test_writes_tsv_sorted_by_key(self, tmp_path):
        bib = tmp_path / "refs.bib"
        bib.write_text(
            "@article{zeta,\n  author={Z, A}, year={2020}, title={Z Paper}\n}\n"
            "@article{alpha,\n  author={A, B}, year={2019}, title={A Paper}\n}\n",
            encoding="utf-8",
        )
        dest = tmp_path / "map.tsv"
        result = build_citation_sort_map(bib, dest)
        assert result == dest
        lines = dest.read_text(encoding="utf-8").strip().split("\n")
        assert len(lines) == 2
        # Sorted by entry key: alpha before zeta
        assert lines[0].startswith("alpha\t")
        assert lines[1].startswith("zeta\t")
        # Each line has key<tab>sort_key
        for line in lines:
            assert "\t" in line

    def test_empty_bib(self, tmp_path):
        bib = tmp_path / "empty.bib"
        bib.write_text("", encoding="utf-8")
        dest = tmp_path / "map.tsv"
        build_citation_sort_map(bib, dest)
        assert dest.read_text(encoding="utf-8") == ""
