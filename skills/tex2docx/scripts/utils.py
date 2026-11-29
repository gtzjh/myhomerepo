"""通用工具函数：日志、错误处理、文件校验、Pandoc 路径解析、LaTeX 花括号与引号解析。"""

from __future__ import annotations

import os
import shutil
from pathlib import Path


def log(message: str) -> None:
    print(f"[LATEX DOCX] {message}")


def fail(message: str) -> None:
    raise RuntimeError(f"[LATEX DOCX] {message}")


def required_file(path: Path, description: str) -> None:
    if not path.is_file():
        fail(f"Missing {description} at: {path}")


def resolve_pandoc(explicit: str | None) -> str:
    if explicit:
        path = shutil.which(explicit) or explicit
        if Path(path).is_file() and os.access(path, os.X_OK):
            return path
        fail(f"Pandoc was not found at: {explicit}")
    path = shutil.which("pandoc")
    if path:
        return path
    fail(
        "Pandoc was not found on PATH. Install Pandoc and rerun, or pass --pandoc-path."
    )


def read_braced_group(
    text: str, start: int, honor_escapes: bool = False
) -> tuple[str, int] | None:
    """Read one balanced LaTeX brace group and return its content/end index.

    When honor_escapes=False: treats all braces equally (original behavior).
    When honor_escapes=True: skips characters after backslash, ignoring escaped braces.
    """
    if start >= len(text) or text[start] != "{":
        return None
    depth = 1
    index = start + 1
    content_start = index
    while index < len(text):
        character = text[index]
        if honor_escapes and character == "\\":
            index += 2
            continue
        if character == "{":
            depth += 1
        elif character == "}":
            depth -= 1
            if depth == 0:
                return text[content_start:index], index + 1
        index += 1
    return None


def read_quoted_group(text: str, start: int) -> tuple[str, int] | None:
    """Read one balanced quoted TeX string and return its content/end index."""
    if start >= len(text) or text[start] != '"':
        return None
    index = start + 1
    chunks: list[str] = []
    escaped = False
    while index < len(text):
        character = text[index]
        if character == '"' and not escaped:
            return "".join(chunks), index + 1
        if character == "\\" and not escaped:
            escaped = True
        else:
            escaped = False
        chunks.append(character)
        index += 1
    return None
