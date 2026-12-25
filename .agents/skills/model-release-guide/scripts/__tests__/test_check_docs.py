import tempfile
import unittest
from decimal import Decimal
from pathlib import Path
from unittest.mock import patch

from check_docs import InputError, evidence_values, missing_decimals, structure_errors


class StructureTest(unittest.TestCase):
    def setUp(self):
        directory = tempfile.TemporaryDirectory()
        self.addCleanup(directory.cleanup)
        self.root = Path(directory.name)

    def link_errors(self, anchor: str) -> list[str]:
        target = self.root / "target.md"
        target.write_text("## 3. 비용: `low` 기준\n\n### 결과\n\n본문 ^block\n\n## 4. 한계\n\n```\n## 코드 안\n```\n", encoding="utf-8")
        return structure_errors("doc.md", [f"[[{self.root}/target#{anchor}|표시]]"])

    def test_열_수가_달라도_빈_줄로_끊긴_행을_찾는다(self):
        lines = ["| 모델 | 점수 |", "| --- | --- |", "| X | 77 |", "", "| Y | 7 | $2 |"]
        self.assertEqual(structure_errors("doc.md", lines), ["doc.md:5: 빈 줄로 표에서 끊긴 행"])

    def test_첫_파이프를_생략한_표에서도_끊긴_행을_찾는다(self):
        lines = ["모델 | 점수", "--- | ---", "X | 77", "", "Y | 7 | $2"]
        self.assertEqual(structure_errors("doc.md", lines), ["doc.md:5: 빈 줄로 표에서 끊긴 행"])

    def test_표_뒤_문장의_코드와_링크_안_파이프는_표가_아니다(self):
        lines = ["모델 | 점수", "--- | ---", "X | 77", "", "`a | b`와 [[#절|표시]]를 본다", "", "# 절"]
        with patch("check_docs.read", return_value="# 절"):
            self.assertEqual(structure_errors("doc.md", lines), [])

    def test_빈_wikilink는_오류다(self):
        self.assertEqual(structure_errors("doc.md", ["[[]]"]), ["doc.md:1: wikilink 대상이 비어 있음"])

    def test_코드_안의_링크는_검사하지_않는다(self):
        self.assertEqual(structure_errors("doc.md", ["`[[없는 문서]]`"]), [])

    def test_있는_절과_블록_링크는_통과한다(self):
        self.assertEqual(self.link_errors("3. 비용: `low` 기준"), [])
        self.assertEqual(self.link_errors("3. 비용 low 기준"), [])
        self.assertEqual(self.link_errors("3. 비용: `low` 기준#결과"), [])
        self.assertEqual(self.link_errors("^block"), [])

    def test_effort만_다른_절_링크는_오류다(self):
        self.assertEqual(
            self.link_errors("3. 비용: `high` 기준"),
            [f"doc.md:1: wikilink 절 없음: {self.root}/target#3. 비용: `high` 기준"],
        )

    def test_다른_상위_절_아래의_절_링크는_오류다(self):
        self.assertEqual(self.link_errors("4. 한계#결과"), [f"doc.md:1: wikilink 절 없음: {self.root}/target#4. 한계#결과"])

    def test_코드_블록_안의_제목은_절이_아니다(self):
        self.assertEqual(self.link_errors("코드 안"), [f"doc.md:1: wikilink 절 없음: {self.root}/target#코드 안"])


class EvidenceTest(unittest.TestCase):
    def evidence(self, name: str, text: str) -> set[Decimal]:
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / name
            path.write_text(text, encoding="utf-8")
            return evidence_values([str(path)])

    def test_벤더_CSV는_점수_비용_CI만_근거로_읽는다(self):
        text = "benchmark,model,effort,score,cost,unit,ci,checked\nBench 4.1,6.3,low,88.25,0.777,pct,1.5,2026-12-25\n"
        self.assertEqual(self.evidence("gpt-frontier.csv", text), {Decimal("88.25"), Decimal("0.777"), Decimal("1.5")})

    def test_계산에서_거부되는_벤더_CSV는_근거로도_쓰지_않는다(self):
        with self.assertRaises(InputError):
            self.evidence("gpt-frontier.csv", "benchmark,model,effort,score,score,cost,unit\nX,A,low,98,9,1,pct\n")

    def test_일반_근거에서도_모델_버전과_링크_경로는_측정값이_아니다(self):
        text = "6.2 Sol은 88.25, Sol 6.1, `gpt-6.3-astra`, `claude-opus-5.6`, [[AI/eval-8.9|결과]]"
        self.assertEqual(self.evidence("notes.md", text), {Decimal("88.25")})

    def test_URL_안의_모델_ID_뒤_숫자는_측정값이_아니다(self):
        self.assertEqual(self.evidence("notes.md", "https://example.com/?q=gpt-6.2%20Astra 88.25"), {Decimal("88.25")})

    def test_델타와_등호_뒤의_음수를_양수_근거로_인정하지_않는다(self):
        added = [("doc.md", 1, "Δ-7.89%p, 차이=−1.25")]
        self.assertEqual(
            missing_decimals(added, {Decimal("7.89"), Decimal("1.25")}), ["doc.md:1: -7.89", "doc.md:1: -1.25"]
        )


if __name__ == "__main__":
    unittest.main()
