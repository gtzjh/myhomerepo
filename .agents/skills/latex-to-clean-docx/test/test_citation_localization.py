"""GB/T 7714 CSL 与 citation_links.lua 的集成测试：按文献语言本地化 et al. / 等、排序与姓名大小写。"""

from __future__ import annotations

import shutil
import subprocess
from pathlib import Path

import pytest

SKILL_DIR = Path(__file__).resolve().parent.parent
CSL_PATH = SKILL_DIR / "references" / "csl" / "chinese-gb7714-2005-author-date.csl"
FILTER_PATH = SKILL_DIR / "scripts" / "citation_links.lua"
PANDOC = shutil.which("pandoc")

BIB_TEXT = """\
@article{liu2013,
  langid = {english},
  author = {Liu, Jianguo and Hull, Vanessa and Batistella, Mateus and DeFries, Ruth},
  title = {Framing sustainability},
  journal = {Ecology and Society},
  year = {2013},
}
@book{forman2014,
  langid = {english},
  author = {Forman, Richard T. T.},
  title = {Urban Ecology},
  publisher = {Cambridge University Press},
  year = {2014},
}
@article{su2023,
  langid = {chinese},
  author = {苏建宾 and 陈都鑫 and 郑东海 and 王某},
  title = {追索为什么},
  journal = {中国科学},
  year = {2023},
}
"""

pytestmark = pytest.mark.skipif(PANDOC is None, reason="Pandoc is not on PATH")


@pytest.fixture(scope="module")
def rendered(tmp_path_factory) -> tuple[str, str]:
    """Render one mixed-language citation cluster and its bibliography."""
    work_dir = tmp_path_factory.mktemp("citations")
    bib_path = work_dir / "refs.bib"
    bib_path.write_text(BIB_TEXT, encoding="utf-8")
    source_path = work_dir / "doc.md"
    source_path.write_text(
        "Text [@liu2013; @su2023; @forman2014].\n\n# Refs\n", encoding="utf-8"
    )
    result = subprocess.run(
        [
            PANDOC,
            str(source_path),
            "--citeproc",
            "--bibliography",
            str(bib_path),
            "--csl",
            str(CSL_PATH),
            "--lua-filter",
            str(FILTER_PATH),
            "--to",
            "plain",
            "--wrap",
            "none",
        ],
        capture_output=True,
        check=True,
        encoding="utf-8",
    )
    citation_text, bibliography_text = result.stdout.split("Refs", 1)
    return citation_text, bibliography_text


class TestEtAlLocalization:
    def test_english_citation_uses_et_al(self, rendered):
        citation_text, _ = rendered
        assert "Liu et al., 2013" in citation_text

    def test_chinese_citation_keeps_deng(self, rendered):
        citation_text, _ = rendered
        assert "苏建宾 等, 2023" in citation_text

    def test_english_bibliography_uses_et_al_without_double_period(self, rendered):
        _, bibliography_text = rendered
        assert "Batistella M, et al. 2013." in bibliography_text
        assert "et al.." not in bibliography_text

    def test_chinese_bibliography_keeps_deng(self, rendered):
        _, bibliography_text = rendered
        assert "郑东海, 等. 2023." in bibliography_text


class TestBibliographyLayout:
    def test_chinese_entries_precede_english_entries(self, rendered):
        _, bibliography_text = rendered
        chinese_position = bibliography_text.index("苏建宾")
        assert chinese_position < bibliography_text.index("Forman")
        assert chinese_position < bibliography_text.index("Liu J")

    def test_english_family_names_are_not_uppercased(self, rendered):
        _, bibliography_text = rendered
        assert "Liu J, Hull V" in bibliography_text
        assert "LIU" not in bibliography_text
        assert "FORMAN" not in bibliography_text
