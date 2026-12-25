#!/usr/bin/env python3
"""모델군 × effort 벤치마크 결과에서 Pareto frontier, 한계 가성비, Daily·승격 사다리 참고값을 계산한다.

입력 CSV 열:
  benchmark  비교 단위 이름. 묶는 조건은 references/evaluation-rules.md §1의 비교 단위를 따른다
  model      모델 이름
  effort     effort 이름 (low, medium, high, xhigh, max 등). 재실행 정책은 low→high처럼 적는다
  score      점수 (높을수록 좋음). unit=pct이면 0~100 백분율이며, 개수는 공개된 전체 수로 나눠 100을 곱한다
  cost       비용 (USD, 0보다 큼). 현재 Daily(incumbent=1)와 excluded가 있는 행만 비울 수 있다
  unit       pct | elo | index — 신뢰구간이 없을 때의 동급 판정 기준을 고른다
  ci         (선택) 95% 신뢰구간의 ± 반폭 (0 이상). score와 같은 척도로 입력한다
  incumbent  (선택) 1이면 현재 Daily 설정, 비우거나 0이면 아님. 이 점수가 Daily 판정의 품질 하한이 된다
  excluded   (선택) 후보에서 뺄 사유 (예: 구 단가, 이전 세대). 값이 있으면 계산에서 빼고 목록으로만 출력한다
  checked    (선택) 점수와 비용을 마지막으로 확인한 날짜. 계산에는 쓰지 않는다

score·cost·ci에는 천 단위 쉼표를 쓸 수 있고, 이때 "1,234.5"처럼 따옴표로 감싼다. 그 밖의 열은 무시한다.
머리글에 적은 열은 선택 열도 행마다 자리를 채운다 (빈 값 가능).

사용법: python3 frontier.py <input.csv> [--benchmark 이름 일부]... [--model 모델] [--drop-ratio 비율]
"""

from __future__ import annotations

import argparse
import csv
import math
import re
import sys
from collections import defaultdict
from dataclasses import dataclass, replace

# 신뢰구간을 공개하지 않는 벤치마크용 기본값. 조정 근거는 references/evaluation-rules.md §3.1에서 관리한다
TIE_THRESHOLD = {"pct": 2.0, "elo": 25.0, "index": 2.0}
MARGINAL_UNIT = {"pct": "%p/$", "elo": "Elo/$", "index": "지수/$"}
DEFAULT_DROP_RATIO = 0.7
REQUIRED_COLUMNS = ("benchmark", "model", "effort", "score", "cost", "unit")


THOUSANDS = re.compile(r"[-+]?\d{1,3}(?:,\d{3})+(?:\.\d+)?")


@dataclass(frozen=True)
class Setting:
    model: str
    effort: str
    score: float
    cost: float | None
    ci: float | None
    incumbent: bool
    excluded: str

    @property
    def label(self) -> str:
        return f"{self.model} `{self.effort}`"

    @property
    def score_text(self) -> str:
        return fmt(self.score) + (f" ±{fmt(self.ci)}" if self.ci is not None else "")

    @property
    def cost_text(self) -> str:
        return f"${fmt(self.cost)}" if self.cost is not None else "비용 미확인"


@dataclass(frozen=True)
class Benchmark:
    name: str
    unit: str
    settings: tuple[Setting, ...]

    @property
    def candidates(self) -> tuple[Setting, ...]:
        return tuple(s for s in self.settings if s.cost is not None and not s.excluded)

    @property
    def floor(self) -> Setting | None:
        return next((s for s in self.settings if s.incumbent), None)


def parse_number(text: str) -> float:
    text = text.strip()
    return float(text.replace(",", "") if THOUSANDS.fullmatch(text) else text)


def load(path: str) -> list[Benchmark]:
    grouped: dict[str, list[Setting]] = defaultdict(list)
    units: dict[str, str] = {}
    seen: set[tuple[str, str, str]] = set()
    with open(path, newline="", encoding="utf-8") as f:
        reader = csv.DictReader(f, strict=True)
        try:
            columns = reader.fieldnames or []
            rows = [(reader.line_num, row) for row in reader]
        except csv.Error as e:
            raise ValueError(f"{reader.line_num + 1}행에서 시작한 행의 CSV 형식 오류: {e}") from e
        missing = [c for c in REQUIRED_COLUMNS if c not in columns]
        if missing:
            raise ValueError(f"필수 열 누락: {', '.join(missing)}")
        if len(set(columns)) != len(columns):
            raise ValueError(f"머리글에 같은 열이 중복됐다: {', '.join(columns)}")
        for line, row in rows:
            absent = [c for c in columns if row[c] is None]
            if absent:
                raise ValueError(f"{line}행: 열이 모자란다: {', '.join(absent)}")
            if None in row:
                raise ValueError(f"{line}행: 열이 머리글보다 많다. 쉼표가 든 값은 따옴표로 감싼다")
            incumbent_text = (row.get("incumbent") or "").strip()
            if incumbent_text not in ("", "0", "1"):
                raise ValueError(f"{line}행: incumbent는 1, 0 또는 빈 값이어야 한다: {incumbent_text!r}")
            incumbent = incumbent_text == "1"
            excluded = (row.get("excluded") or "").strip()
            empty = [c for c in REQUIRED_COLUMNS if not row[c].strip()]
            if empty == ["cost"] and (incumbent or excluded):
                empty = []
            if empty:
                raise ValueError(f"{line}행: 필수 값 누락: {', '.join(empty)}")
            name = row["benchmark"].strip()
            unit = row["unit"].strip()
            if unit not in TIE_THRESHOLD:
                raise ValueError(f"{line}행: unit은 {', '.join(TIE_THRESHOLD)} 중 하나여야 한다: {unit!r}")
            if units.setdefault(name, unit) != unit:
                raise ValueError(f"{line}행: {name}의 unit이 섞여 있다")
            key = (name, row["model"].strip(), row["effort"].strip())
            if key in seen:
                raise ValueError(f"{line}행: 같은 설정이 중복됐다: {' / '.join(key)}")
            seen.add(key)
            try:
                score = parse_number(row["score"])
                cost = parse_number(row["cost"]) if row["cost"].strip() else None
                ci_text = (row.get("ci") or "").strip()
                ci = parse_number(ci_text) if ci_text else None
            except ValueError as e:
                raise ValueError(f"{line}행: 숫자가 아닌 값이 있다 ({e})") from e
            if not all(math.isfinite(v) for v in (score, cost, ci) if v is not None):
                raise ValueError(f"{line}행: 유한한 숫자가 아닌 값이 있다")
            if unit == "pct" and not 0 <= score <= 100:
                raise ValueError(f"{line}행: unit=pct의 score는 0~100이어야 한다")
            if cost is not None and cost <= 0:
                raise ValueError(f"{line}행: cost는 0보다 커야 한다")
            if ci is not None and ci < 0:
                raise ValueError(f"{line}행: ci는 0 이상이어야 한다")
            grouped[name].append(
                Setting(
                    model=key[1],
                    effort=key[2],
                    score=score,
                    cost=cost,
                    ci=ci,
                    incumbent=incumbent,
                    excluded=excluded,
                )
            )
    benchmarks = [Benchmark(name, units[name], tuple(s)) for name, s in grouped.items()]
    for b in benchmarks:
        if sum(s.incumbent for s in b.settings) > 1:
            raise ValueError(f"{b.name}: incumbent는 하나만 지정한다")
    return benchmarks


def single_model(b: Benchmark, model: str) -> Benchmark:
    # 단독 곡선은 effort 사이의 선택만 보므로 품질 하한을 넣지 않는다
    settings = tuple(replace(s, incumbent=False) for s in b.settings if s.model == model)
    return Benchmark(f"{b.name} · {model} 단독", b.unit, settings)


def pareto_order(s: Setting) -> tuple:
    # 점수와 비용이 같으면 행 순서와 무관하게 max가 아니고 CI가 좁은 설정이 역할 판정을 대표한다
    return (s.cost, -s.score, s.effort == "max", math.inf if s.ci is None else s.ci, s.model, s.effort)


def pareto(settings: tuple[Setting, ...]) -> tuple[list[Setting], dict[Setting, Setting], dict[Setting, list[Setting]]]:
    ordered = sorted(settings, key=pareto_order)
    front: list[Setting] = []
    dominated: dict[Setting, Setting] = {}
    same: dict[Setting, list[Setting]] = defaultdict(list)  # 점수와 비용이 모두 같은 설정
    for s in ordered:
        if front and (s.score, s.cost) == (front[-1].score, front[-1].cost):
            same[front[-1]].append(s)
        elif front and s.score <= front[-1].score:
            dominated[s] = front[-1]
        else:
            front.append(s)
    return front, dominated, same


def marginals(front: list[Setting]) -> list[float | None]:
    return [None] + [
        (front[i].score - front[i - 1].score) / (front[i].cost - front[i - 1].cost) for i in range(1, len(front))
    ]


def is_tie(higher: Setting, lower: Setting, unit: str) -> bool:
    gain = higher.score - lower.score
    # 경계와 같은 값이 부동소수점 오차로 다르게 판정되지 않게 한다
    if higher.ci is not None and lower.ci is not None:
        overlap = higher.ci + lower.ci
        return gain <= overlap or math.isclose(gain, overlap, rel_tol=1e-9)
    threshold = TIE_THRESHOLD[unit]
    return gain < threshold and not math.isclose(gain, threshold, rel_tol=1e-9)


def floor_start(front: list[Setting], floor: Setting | None) -> int | None:
    if floor is None:
        return 0
    return next((i for i, s in enumerate(front) if s.score >= floor.score), None)


def pick_daily(front: list[Setting], m: list[float | None], start: int, drop_ratio: float, unit: str) -> int:
    if len(front) < 3:
        return next(i for i in range(start, len(front)) if is_tie(front[-1], front[i], unit))
    # 저가 모델의 낮은 effort는 절대 비용이 작아 한계 가성비가 과대 계산되므로, 하한 미만 설정은 급락 지점으로 고르지 않는다
    for i in range(max(start + 1, 2), len(front)):
        prev, cur = m[i - 1], m[i]
        if prev is None or cur is None:
            continue
        # 비율이 정확히 drop_ratio인 구간은 급락이 아니다. 부동소수점 오차로 미만이 되지 않게 한다
        threshold = prev * drop_ratio
        if cur < threshold and not math.isclose(cur, threshold, rel_tol=1e-9):
            return i - 1
    return len(front) - 1


def ladder(front: list[Setting], daily: int, unit: str) -> list[int]:
    rungs = [daily]
    for i in range(daily + 1, len(front)):
        if not is_tie(front[i], front[rungs[-1]], unit):
            rungs.append(i)
    return rungs


def fmt(value: float) -> str:
    return f"{value:,.4g}" if abs(value) < 1000 else f"{value:,.0f}"


def render(b: Benchmark, drop_ratio: float) -> str:
    floor = b.floor
    notes = []
    if floor is None:
        notes.append("품질 하한: 없음 (incumbent 미지정)")
    else:
        floor_only = " (하한에만 사용)" if floor not in b.candidates else ""
        notes.append(f"품질 하한: 현재 Daily {floor.label} {floor.score_text}{floor_only}")
        if floor.excluded and not floor.excluded.startswith("구 단가"):
            notes.append(f"주의: 하한이 후보에서 제외한 설정이다 ({floor.excluded}). 옛 하한을 재현할 때만 쓴다")
    excluded = [s for s in b.settings if s.excluded]
    excluded_lines = ["", "계산 제외:", ""] if excluded else []
    excluded_lines += [f"- {s.label} ({s.score_text}, {s.cost_text}): {s.excluded}" for s in excluded]
    if not b.candidates:
        notes.append("계산 불가: 비용이 있는 후보가 없다")
        return "\n".join([f"### {b.name}", "", *(f"- {n}" for n in notes), *excluded_lines, ""])

    front, dominated, same = pareto(b.candidates)
    m = marginals(front)
    start = floor_start(front, floor)
    if start is None:
        notes.append("하한 미달: 후보 중 품질 하한 이상이 없어 Daily·Hard 참고값을 내지 않는다")
    if len(front) < 3:
        notes.append("frontier 설정이 3개 미만이라 급락을 판정하지 못한다")
    notes.append(f"동급 판정: 두 설정 모두 CI가 있으면 CI 겹침, 아니면 차이 < {fmt(TIE_THRESHOLD[b.unit])} ({b.unit})")

    roles: dict[int, str] = {}
    if start is not None:
        daily = pick_daily(front, m, start, drop_ratio, b.unit)
        rungs = ladder(front, daily, b.unit)
        last_resort = rungs[-1] if len(rungs) > 1 and front[rungs[-1]].effort == "max" else None
        hard_candidates = [r for r in rungs[1:] if r != last_resort]
        hard = hard_candidates[-1] if hard_candidates else daily
        roles[daily] = "Daily"
        for r in rungs[1:]:
            roles[r] = "승격 단계"
        roles[hard] = "Daily = Hard" if hard == daily else "Hard"
        if last_resort is not None:
            roles[last_resort] = "최후 승격"

    lines = [f"### {b.name}", ""]
    lines += [f"- {n}" for n in notes]
    lines += [
        "",
        f"| 설정 | 점수 | 비용 | 한계 가성비 ({MARGINAL_UNIT[b.unit]}) | 직전 구간 대비 | 참고 역할 |",
        "| --- | ---: | ---: | ---: | ---: | --- |",
    ]
    for i, s in enumerate(front):
        prev = m[i - 1] if i >= 2 else None
        cur = m[i]
        ratio = f"{cur / prev:.2f}" if prev and cur is not None else "—"
        marginal = fmt(cur) if cur is not None else "—"
        tied = (s, *same.get(s, []))
        label = " = ".join(x.label for x in tied)
        score = s.score_text if len({x.ci for x in tied}) == 1 else " = ".join(x.score_text for x in tied)
        lines.append(f"| {label} | {score} | {s.cost_text} | {marginal} | {ratio} | {roles.get(i, '')} |")
    if dominated:
        lines += ["", "지배당한 설정:", ""]
        lines += [
            f"- {s.label} ({s.score_text}, {s.cost_text}) ← {by.label}"
            for s, by in sorted(dominated.items(), key=lambda kv: kv[0].cost)
        ]
    lines += excluded_lines
    lines.append("")
    return "\n".join(lines)


def positive_ratio(text: str) -> float:
    value = float(text)
    if not math.isfinite(value) or value <= 0:
        raise argparse.ArgumentTypeError("유한한 양수여야 한다")
    return value


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("csv")
    parser.add_argument(
        "--drop-ratio",
        type=positive_ratio,
        default=DEFAULT_DROP_RATIO,
        help=f"한계 가성비가 직전 구간의 이 비율 미만이면 급락으로 본다 (기본 {DEFAULT_DROP_RATIO})",
    )
    parser.add_argument("--benchmark", action="append", help="이름에 이 문자열이 든 비교 단위만 계산한다. 여러 번 쓸 수 있다")
    parser.add_argument("--model", help="비교 단위마다 이 모델의 effort만 품질 하한 없이 계산한다 (단독 곡선)")
    args = parser.parse_args()
    try:
        benchmarks = load(args.csv)
    except (OSError, ValueError) as e:
        print(f"입력 오류: {e}", file=sys.stderr)
        return 1
    if args.benchmark:
        benchmarks = [b for b in benchmarks if any(text in b.name for text in args.benchmark)]
    if args.model:
        benchmarks = [single for b in benchmarks if (single := single_model(b, args.model)).settings]
    if not benchmarks:
        print("입력 오류: --benchmark·--model 조건에 맞는 비교 단위가 없다", file=sys.stderr)
        return 1
    print(f"급락 비율 {args.drop_ratio}. 결과는 판단 보조용 참고값이다.\n")
    print("\n".join(render(b, args.drop_ratio) for b in benchmarks))
    return 0


if __name__ == "__main__":
    sys.exit(main())
