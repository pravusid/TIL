import tempfile
import unittest
from pathlib import Path

from frontier import DEFAULT_DROP_RATIO, load, render

HEADER = "benchmark,model,effort,score,cost,unit,ci,incumbent,excluded,checked"


def load_rows(*rows: str, header: str = HEADER):
    with tempfile.TemporaryDirectory() as directory:
        path = Path(directory) / "input.csv"
        path.write_text("\n".join([header, *rows]) + "\n", encoding="utf-8")
        return load(str(path))


def table(*rows: str) -> dict[str, tuple[str, str]]:
    """설정마다 (점수, 참고 역할)을 돌려준다."""
    output = render(load_rows(*rows)[0], DEFAULT_DROP_RATIO)
    cells = [[c.strip() for c in line.split("|")[1:-1]] for line in output.splitlines() if line.startswith("| ")]
    return {row[0]: (row[1], row[5]) for row in cells[2:]}


class LoadTest(unittest.TestCase):
    def test_닫히지_않은_따옴표는_오류다(self):
        with self.assertRaisesRegex(ValueError, "^2행"):
            load_rows('X,A,low,60,1,pct,,,,"2026-12-25', "X,A,high,80,2,pct,,,,2026-12-25")

    def test_선택_열의_쉼표가_빠진_행은_오류다(self):
        with self.assertRaisesRegex(ValueError, "checked"):
            load_rows("X,A,low,60,1,pct,,,2026-12-25")

    def test_중복된_머리글은_오류다(self):
        with self.assertRaisesRegex(ValueError, "중복"):
            load_rows("X,A,low,98,9,1,pct", header="benchmark,model,effort,score,score,cost,unit")

    def test_제외한_행은_비용을_비울_수_있고_후보가_아니다(self):
        benchmark = load_rows("X,A,low,60,,pct,,,이전 세대,", "X,B,low,70,1,pct,,1,,")[0]
        self.assertEqual([s.label for s in benchmark.candidates], ["B `low`"])

    def test_제외하지_않은_행의_빈_비용은_오류다(self):
        with self.assertRaisesRegex(ValueError, "cost"):
            load_rows("X,A,low,60,,pct,,,,")


class RoleTest(unittest.TestCase):
    def test_점수와_비용이_같으면_행_순서와_무관하게_max가_아닌_설정으로_판정한다(self):
        rows = ["X,A,low,60,1,pct,1,,,", "X,A,medium,80,2,pct,1,,,"]
        tied = ["X,B,max,85,3,pct,1,,,", "X,C,high,85,3,pct,5,,,"]
        expected = {
            "A `low`": ("60 ±1", ""),
            "A `medium`": ("80 ±1", "Daily = Hard"),
            "C `high` = B `max`": ("85 ±5 = 85 ±1", ""),
        }
        self.assertEqual(table(*rows, *tied), expected)
        self.assertEqual(table(*rows, *reversed(tied)), expected)

    def test_점수와_비용이_같으면_CI가_좁은_설정으로_승격을_판정한다(self):
        rows = ["X,A,low,60,1,pct,1,,,", "X,A,medium,80,2,pct,1,,,"]
        tied = ["X,B,high,85,3,pct,5,,,", "X,C,high,85,3,pct,1,,,"]
        for order in (tied, tied[::-1]):
            self.assertEqual(table(*rows, *order)["C `high` = B `high`"], ("85 ±1 = 85 ±5", "Hard"))

    def test_점수와_비용이_같고_반올림한_CI만_같으면_설정별로_표시한다(self):
        self.assertEqual(
            table("X,A,high,85,3,pct,3.9999,,,", "X,B,high,85,3,pct,4.0001,,,"),
            {"A `high` = B `high`": ("85 ±4 = 85 ±4", "Daily = Hard")},
        )

    def test_설정이_둘이고_동급이면_싼_설정이_Daily다(self):
        self.assertEqual(
            table("X,A,xhigh,63.3,23,pct,,,,", "X,A,max,64.7,27,pct,,,,"),
            {"A `xhigh`": ("63.3", "Daily = Hard"), "A `max`": ("64.7", "")},
        )

    def test_설정이_둘이고_동급이_아니면_최상위가_Daily다(self):
        self.assertEqual(
            table("X,A,low,60,1,pct,,,,", "X,A,high,62,2,pct,,,,"),
            {"A `low`": ("60", ""), "A `high`": ("62", "Daily = Hard")},
        )

    def test_설정이_둘이어도_하한_미만은_Daily가_아니다(self):
        self.assertEqual(
            table("X,A,low,60,1,pct,,,,", "X,A,high,61,2,pct,,1,,"),
            {"A `low`": ("60", ""), "A `high`": ("61", "Daily = Hard")},
        )


class FloorWarningTest(unittest.TestCase):
    def warnings(self, excluded: str) -> int:
        benchmark = load_rows(f"X,Old,low,60,1,pct,,1,{excluded},", "X,A,low,70,1,pct,,,,")[0]
        return render(benchmark, DEFAULT_DROP_RATIO).count("- 주의: 하한")

    def test_이전_세대_하한은_경고한다(self):
        self.assertEqual(self.warnings("이전 세대"), 1)

    def test_구_단가_하한은_경고하지_않는다(self):
        self.assertEqual(self.warnings("구 단가(2026-12-01)"), 0)


if __name__ == "__main__":
    unittest.main()
