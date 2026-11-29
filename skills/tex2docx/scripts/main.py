#!/usr/bin/env python3
"""命令行入口：解析参数并调用转换管道，将 LaTeX 文档转换为 DOCX。"""

from __future__ import annotations

import sys
from pathlib import Path

_SCRIPTS_DIR = str(Path(__file__).resolve().parent)
if _SCRIPTS_DIR not in sys.path:
    sys.path.insert(0, _SCRIPTS_DIR)

import argparse
import subprocess

from convert import convert


def parser() -> argparse.ArgumentParser:
    argument_parser = argparse.ArgumentParser(
        description="Convert LaTeX to a clean review DOCX with Python."
    )
    argument_parser.add_argument("--tex-path", required=True, type=Path)
    argument_parser.add_argument("--bib-path", type=Path)
    argument_parser.add_argument("--output-path", type=Path)
    argument_parser.add_argument("--reference-docx-path", type=Path)
    argument_parser.add_argument("--csl-path", type=Path)
    argument_parser.add_argument("--citation-links-filter-path", type=Path)
    argument_parser.add_argument("--pandoc-path")
    return argument_parser


def main() -> int:
    try:
        convert(parser().parse_args())
    except (RuntimeError, OSError, subprocess.SubprocessError) as exc:
        print(str(exc), file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
