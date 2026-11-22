#!/usr/bin/env python3
"""모델군 × effort 벤치마크 결과에서 Pareto frontier, 한계 가성비, Daily·승격 사다리 참고값을 계산한다.

입력 CSV 열:
  benchmark  비교 단위 이름. 벤치마크 이름·버전·harness·fallback 처리·비용 종류가 같은 결과만 묶는다
  model      모델 이름
  effort     effort 이름 (low, medium, high, xhigh, max 등). 재실행 정책은 low→high처럼 적는다
  score      점수 (높을수록 좋음). unit=pct이면 0~100 백분율이며, 개수는 공개된 전체 수로 나눠 100을 곱한다
  cost       작업당 비용 (USD, 0보다 큼)
  unit       pct | elo | index — 신뢰구간이 없을 때의 동급 판정 기준을 고른다
  ci         (선택) 공개된 ± 반폭. score와 같은 척도로 입력한다
  incumbent  (선택) 1이면 현재 Daily 설정. 이 점수가 Daily 판정의 품질 하한이 된다

그 밖의 열은 무시한다.

사용법: python3 frontier.py <input.csv> [--drop-ratio 비율]
"""

from __future__ import annotations

import argparse
import csv
import sys
from collections import defaultdict
from dataclasses import dataclass

# 신뢰구간을 공개하지 않는 벤치마크용 기본값. 사용자와 합의한 값이며 조정 근거는 references/evaluation-rules.md §3.1에서 관리한다
TIE_THRESHOLD = {"pct": 2.0, "elo": 25.0, "index": 2.0}
# calibration.csv의 기존 TIL Daily 판단 10건을 모두 재현하는 값. 0.5에서는 단일 모델 4건이 한 단계 높게 나왔다
DEFAULT_DROP_RATIO = 0.7
REQUIRED_COLUMNS = ("benchmark", "model", "effort", "score", "cost", "unit")


@dataclass(frozen=True)
class Setting:
    model: str
    effort: str
    score: float
    cost: float
    ci: float | None
    incumbent: bool

    @property
    def label(self) -> str:
        return f"{self.model} `{self.effort}`"


@dataclass(frozen=True)
class Benchmark:
    name: str
    unit: str
    settings: tuple[Setting, ...]

    @property
    def floor(self) -> Setting | None:
        return next((s for s in self.settings if s.incumbent), None)


def load(path: str) -> list[Benchmark]:
    grouped: dict[str, list[Setting]] = defaultdict(list)
    units: dict[str, str] = {}
    with open(path, newline="", encoding="utf-8") as f:
        reader = csv.DictReader(f)
        missing = [c for c in REQUIRED_COLUMNS if c not in (reader.fieldnames or [])]
        if missing:
            raise ValueError(f"필수 열 누락: {', '.join(missing)}")
        for line, row in enumerate(reader, start=2):
            name = row["benchmark"].strip()
            unit = row["unit"].strip()
            if unit not in TIE_THRESHOLD:
                raise ValueError(f"{line}행: unit은 {', '.join(TIE_THRESHOLD)} 중 하나여야 한다: {unit!r}")
            if units.setdefault(name, unit) != unit:
                raise ValueError(f"{line}행: {name}의 unit이 섞여 있다")
            try:
                score = float(row["score"])
                cost = float(row["cost"])
                ci_text = (row.get("ci") or "").strip()
                ci = float(ci_text) if ci_text else None
            except ValueError as e:
                raise ValueError(f"{line}행: 숫자가 아닌 값이 있다 ({e})") from e
            if cost <= 0:
                raise ValueError(f"{line}행: cost는 0보다 커야 한다")
            grouped[name].append(
                Setting(
                    model=row["model"].strip(),
                    effort=row["effort"].strip(),
                    score=score,
                    cost=cost,
                    ci=ci,
                    incumbent=(row.get("incumbent") or "").strip() == "1",
                )
            )
    benchmarks = [Benchmark(name, units[name], tuple(s)) for name, s in grouped.items()]
    for b in benchmarks:
        if sum(s.incumbent for s in b.settings) > 1:
            raise ValueError(f"{b.name}: incumbent는 하나만 지정한다")
    return benchmarks


def pareto(settings: tuple[Setting, ...]) -> tuple[list[Setting], dict[Setting, Setting]]:
    ordered = sorted(settings, key=lambda s: (s.cost, -s.score))
    front: list[Setting] = []
    dominated: dict[Setting, Setting] = {}
    for s in ordered:
        if front and s.score <= front[-1].score:
            dominated[s] = front[-1]
        else:
            front.append(s)
    return front, dominated


def marginals(front: list[Setting]) -> list[float | None]:
    return [None] + [
        (front[i].score - front[i - 1].score) / (front[i].cost - front[i - 1].cost) for i in range(1, len(front))
    ]


def is_tie(higher: Setting, lower: Setting, unit: str) -> bool:
    gain = higher.score - lower.score
    if higher.ci is not None and lower.ci is not None:
        return gain <= higher.ci + lower.ci
    return gain < TIE_THRESHOLD[unit]


def floor_start(front: list[Setting], floor: Setting | None) -> int | None:
    if floor is None:
        return 0
    return next((i for i, s in enumerate(front) if s.score >= floor.score), None)


def pick_daily(front: list[Setting], m: list[float | None], start: int, drop_ratio: float) -> int:
    # 저가 모델의 낮은 effort는 절대 비용이 작아 한계 가성비가 과대 계산되므로, 품질 하한 미만 구간은 급락 판정에서 제외한다
    for i in range(max(start + 1, 2), len(front)):
        prev, cur = m[i - 1], m[i]
        if prev is not None and cur is not None and cur < prev * drop_ratio:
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
    front, dominated = pareto(b.settings)
    m = marginals(front)
    floor = b.floor
    start = floor_start(front, floor)

    notes: list[str] = []
    if floor is None:
        notes.append("품질 하한: 없음 (incumbent 미지정)")
    else:
        notes.append(f"품질 하한: 현재 Daily {floor.label} {fmt(floor.score)}")
    if start is None:
        notes.append("품질 하한 이상인 설정이 없어 frontier 최상위를 Daily 참고값으로 둔다")
        start = len(front) - 1
    if len(front) < 3:
        notes.append("frontier 구간이 2개 미만이라 급락을 판정하지 못한다")
    notes.append(f"동급 판정: 두 설정 모두 CI가 있으면 CI 겹침, 아니면 차이 < {fmt(TIE_THRESHOLD[b.unit])} ({b.unit})")

    daily = pick_daily(front, m, start, drop_ratio)
    rungs = ladder(front, daily, b.unit)
    last_resort = rungs[-1] if len(rungs) > 1 and front[rungs[-1]].effort == "max" else None
    hard_candidates = [r for r in rungs[1:] if r != last_resort]
    hard = hard_candidates[-1] if hard_candidates else daily

    roles: dict[int, str] = {daily: "Daily"}
    for r in rungs[1:]:
        roles[r] = "승격 단계"
    roles[hard] = "Daily = Hard" if hard == daily else "Hard"
    if last_resort is not None:
        roles[last_resort] = "최후 승격"

    lines = [f"### {b.name}", ""]
    lines += [f"- {n}" for n in notes]
    lines += [
        "",
        "| 설정 | 점수 | 작업당 비용 | 한계 가성비 | 직전 구간 대비 | 참고 역할 |",
        "| --- | ---: | ---: | ---: | ---: | --- |",
    ]
    for i, s in enumerate(front):
        prev = m[i - 1] if i >= 2 else None
        cur = m[i]
        ratio = f"{cur / prev:.2f}" if prev and cur is not None else "—"
        marginal = fmt(cur) if cur is not None else "—"
        lines.append(f"| {s.label} | {fmt(s.score)} | ${s.cost:.4g} | {marginal} | {ratio} | {roles.get(i, '')} |")
    if dominated:
        lines += ["", "지배당한 설정:", ""]
        lines += [
            f"- {s.label} ({fmt(s.score)}, ${s.cost:.4g}) ← {by.label}"
            for s, by in sorted(dominated.items(), key=lambda kv: kv[0].cost)
        ]
    lines.append("")
    return "\n".join(lines)


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("csv")
    parser.add_argument(
        "--drop-ratio",
        type=float,
        default=DEFAULT_DROP_RATIO,
        help=f"한계 가성비가 직전 구간의 이 비율 미만이면 급락으로 본다 (기본 {DEFAULT_DROP_RATIO})",
    )
    args = parser.parse_args()
    try:
        benchmarks = load(args.csv)
    except (OSError, ValueError) as e:
        print(f"입력 오류: {e}", file=sys.stderr)
        return 1
    print(f"급락 비율 {args.drop_ratio}. 결과는 판단 보조용 참고값이다.\n")
    print("\n".join(render(b, args.drop_ratio) for b in benchmarks))
    return 0


if __name__ == "__main__":
    sys.exit(main())
