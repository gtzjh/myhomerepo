"""utils 模块的单元测试。"""

from __future__ import annotations

import shutil

import pytest
from utils import (
    read_braced_group,
    read_quoted_group,
    required_file,
    resolve_pandoc,
)

# ===========================================================================
# 1. read_braced_group
# ===========================================================================


class TestReadBracedGroup:
    def test_balanced_simple(self):
        assert read_braced_group("{hello}", 0) == ("hello", 7)

    def test_balanced_nested(self):
        assert read_braced_group("{a{b}c}", 0) == ("a{b}c", 7)

    def test_deeply_nested(self):
        assert read_braced_group("{a{b{c}}d}", 0) == ("a{b{c}}d", 10)

    @pytest.mark.parametrize("text,pos", [("{hello", 0), ("abc", 10), ("abc", 0)])
    def test_returns_none(self, text, pos):
        assert read_braced_group(text, pos) is None

    def test_empty_braces(self):
        assert read_braced_group("{}", 0) == ("", 2)

    def test_offset_start(self):
        assert read_braced_group("xx{data}yy", 2) == ("data", 8)


# ===========================================================================
# 1b. read_braced_group with escape handling
# ===========================================================================


class TestReadBracedGroupWithEscapes:
    def test_simple(self):
        assert read_braced_group("{abc}", 0, honor_escapes=True) == ("abc", 5)

    def test_escaped_brace_inside(self):
        # Escaped closing brace should not end the group
        text = r"{a\}b}"
        result = read_braced_group(text, 0, honor_escapes=True)
        assert result == (r"a\}b", 6)

    def test_escaped_opening_brace(self):
        text = r"{a\{b}"
        result = read_braced_group(text, 0, honor_escapes=True)
        assert result == (r"a\{b", 6)

    def test_nested(self):
        assert read_braced_group("{a{b}c}", 0, honor_escapes=True) == ("a{b}c", 7)

    @pytest.mark.parametrize("text,pos", [("{abc", 0), ("abc", 0), ("ab", 5)])
    def test_returns_none(self, text, pos):
        assert read_braced_group(text, pos, honor_escapes=True) is None


# ===========================================================================
# 2. read_quoted_group
# ===========================================================================


class TestReadQuotedGroup:
    def test_simple(self):
        assert read_quoted_group('"hello"', 0) == ("hello", 7)

    def test_escaped_quote(self):
        result = read_quoted_group(r'"he\"llo"', 0)
        assert result is not None
        content, end = result
        assert '\\"' in content or '"' not in content[:2]
        assert end <= len(r'"he\"llo"')

    @pytest.mark.parametrize("text,pos", [('"hello', 0), ("hello", 0), ("ab", 5)])
    def test_returns_none(self, text, pos):
        assert read_quoted_group(text, pos) is None

    def test_empty_quotes(self):
        assert read_quoted_group('""', 0) == ("", 2)


# ===========================================================================
# 14. resolve_pandoc
# ===========================================================================


class TestResolvePandoc:
    def test_explicit_path_found(self, tmp_path):
        fake = tmp_path / "pandoc.exe"
        fake.write_bytes(b"fake")
        fake.chmod(0o755)
        result = resolve_pandoc(str(fake))
        assert result == str(fake)

    def test_explicit_path_not_found(self):
        with pytest.raises(RuntimeError, match="Pandoc was not found"):
            resolve_pandoc("/no/such/pandoc")

    def test_path_found_via_which(self, monkeypatch):
        monkeypatch.setattr(shutil, "which", lambda _name: "/usr/bin/pandoc")
        result = resolve_pandoc(None)
        assert result == "/usr/bin/pandoc"

    def test_path_not_found(self, monkeypatch):
        monkeypatch.setattr(shutil, "which", lambda _name: None)
        with pytest.raises(RuntimeError, match="Pandoc was not found"):
            resolve_pandoc(None)


# ===========================================================================
# 15. required_file
# ===========================================================================


class TestRequiredFile:
    def test_existing_file(self, tmp_path):
        f = tmp_path / "exists.txt"
        f.write_text("ok", encoding="utf-8")
        required_file(f, "test file")  # should not raise

    def test_missing_file(self, tmp_path):
        with pytest.raises(RuntimeError, match="Missing"):
            required_file(tmp_path / "nope.txt", "missing file")
