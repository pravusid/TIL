#!/usr/bin/env python3
"""작성·수정한 문서의 wikilink와 절 링크, 표, 코드 블록 닫힘과 새로 넣은 소수 수치를 검사한다.

사용법 (저장소 루트에서):
  python3 check_docs.py <문서>... [--before <편집 전 사본 디렉터리> --evidence <근거 파일>...]

--before    저장소 루트와 같은 상대 경로로 둔 편집 전 사본. 사본이 없는 문서는 전체를 새 내용으로 본다
--evidence  근거 표·노트·frontier 출력. 추가된 줄의 소수가 이 파일들에 없으면 출력한다. .csv는 셀 단위로, 벤더 CSV(*-frontier.csv)는 score·cost·ci만 읽는다

종료 코드: 0 정상, 1 문서 구조 오류, 2 입력 오류. 근거에서 찾지 못한 수치는 확인 후보로만 출력한다.
`3.13절` 같은 절 번호와 `GPT-6.2`, `6.2 Sol`, `Opus 5.6` 같은 모델 버전, wikilink 경로는 후보와 근거에서 뺀다. 계산한 비율·차이는 후보에 나오며, 정수와 수치의 의미(모델·effort·단위)는 검사하지 않는다.
"""

from __future__ import annotations

import argparse
import csv
import difflib
import re
import sys
from decimal import ROUND_HALF_UP, Decimal, localcontext
from pathlib import Path

from frontier import load

URL = re.compile(r"https?://[^\s)>\]|,\"]+")
WIKILINK = re.compile(r"\[\[((?:(?!\]\]|\[\[).)*)\]\]")
# [[글자](URL)]은 wikilink가 아니다
UNCLOSED_WIKILINK = re.compile(r"\[\[(?![^\]]*\]\()")
WIKILINK_PATH = re.compile(r"\[\[[^\]|]*(?:\|([^\]]*))?\]\]")
INLINE_CODE = re.compile(r"(?<!`)(`+)(?!`).+?(?<!`)\1(?!`)")
# 먼저 시작한 쪽을 택해, 코드 안의 링크는 건너뛰고 링크 안의 코드는 내용을 남긴다
CODE_OR_WIKILINK = re.compile(f"{INLINE_CODE.pattern}|{WIKILINK.pattern}")
THOUSANDS = re.compile(r"(?<![\d.,])\d{1,3}(?:,\d{3})+(?![\d,])")
# 뺄셈 기호는 앞이 줄 시작이나 구분 문자일 때만 부호로 본다 (GPT-6.3, 5.6-7.2의 -는 부호가 아니다)
SIGN = r"(?:(?<![^\s(\[|,:~*$€£→·/Δ=])[-−][$€£]?)?"
# 한글 조사나 접두어가 붙은 수치도 읽도록 \w 대신 ASCII 문자로 경계를 정한다
EXPONENT = r"[eE][+-]?\d{1,2}(?![A-Za-z0-9_])"
DECIMAL = re.compile(SIGN + rf"(?<![A-Za-z0-9_.])(?:\d+(?:\.\d+)?{EXPONENT}|\d+\.\d+)(?![A-Za-z0-9_.]*\.\d)")
NUMBER = re.compile(SIGN + rf"\d+(?:\.\d+)?(?:{EXPONENT})?")
SECTION_REF = re.compile(r"(?<![\d.])\d+\.\d+(?:[·~–,]\s?\d+\.\d+)*절(?!대|감|반|약)")
MODEL_VERSION = re.compile(
    r"(?i:GPT)-\d\.\d(?!\d)"
    r"|(?<![\d.$])\d\.\d (?=(?:Sol|Astra|Terra|Luna)(?![A-Za-z0-9_]))"
    r"|(?<![A-Za-z0-9_])(?:Sol|Astra|Terra|Luna) \d\.\d(?![\d%점배])"
    r"|(?i:Opus|Sonnet|Haiku|Fable|Mythos)[ -]\d\.\d(?![\d%점])"
)
PIPE = re.compile(r"(?<!\\)\|")
DELIMITER = re.compile(r"\|?\s*:?-+:?\s*(?:\|\s*:?-+:?\s*)*\|?")
QUOTE_PREFIX = re.compile(r"^[\s>]*")
LIST_MARKER = re.compile(r"(?:[-*+]|\d+[.)])\s+")
NEW_BLOCK = re.compile(r"#{1,6}\s|(?:[-*+]|\d+[.)])\s")
FENCE_OPEN = re.compile(r"[\s>]*(?:(?:[-*+]|\d+[.)])\s+)*(`{3,}(?=[^`]*$)|~{3,})")
FENCE_CLOSE = re.compile(r"[\s>]*(`{3,}|~{3,})\s*$")


class InputError(Exception):
    pass


def read(path: str | Path) -> str:
    try:
        return Path(path).read_text(encoding="utf-8")
    except (OSError, UnicodeError) as e:
        raise InputError(f"{path}: {e}") from e


def without_fences(lines: list[str]) -> tuple[list[tuple[int, str]], int | None]:
    """코드 블록 밖의 줄과, 닫히지 않은 코드 블록이 있으면 그 시작 줄 번호를 돌려준다."""
    kept, fence, opened = [], None, 0
    for no, line in enumerate(lines, start=1):
        if fence is not None:
            closing = FENCE_CLOSE.match(line)
            if closing and closing[1].startswith(fence):
                fence = None
        elif opening := FENCE_OPEN.match(line):
            fence, opened = opening[1], no
        else:
            kept.append((no, line))
    return kept, opened if fence is not None else None


def heading_key(text: str) -> str:
    """Obsidian이 절 링크에서 무시하는 기호를 뺀 비교용 제목."""
    return " ".join(re.sub(r"[#|^:%\\\[\]`]", " ", text).split()).casefold()


def has_anchor(path: str | Path, anchor: str) -> bool:
    outside, _ = without_fences(read(path).splitlines())
    block = anchor.rpartition("#")[2].strip()
    if block.startswith("^"):
        return any(line.rstrip().endswith(block) for _, line in outside)
    *parents, name = map(heading_key, anchor.split("#"))
    ancestors: list[tuple[int, str]] = []
    for _, line in outside:
        heading = re.fullmatch(r"[\s>]*(#{1,6})\s+(.*?)(?:\s+#+)?\s*", line)
        if not heading:
            continue
        level, key = len(heading[1]), heading_key(heading[2])
        ancestors = [a for a in ancestors if a[0] < level]
        remaining = iter([a[1] for a in ancestors])
        if key == name and all(parent in remaining for parent in parents):
            return True
        ancestors.append((level, key))
    return False


def column_count(row: str) -> int:
    pipes = len(PIPE.findall(row))
    return pipes + 1 - row.startswith("|") - bool(re.search(r"(?<!\\)\|$", row))


def structure_errors(doc: str, lines: list[str]) -> list[str]:
    errors = []
    kept = []
    outside, unclosed = without_fences(lines)
    if unclosed is not None:
        errors.append(f"{doc}:{unclosed}: 닫히지 않은 코드 블록 (이후 줄은 검사하지 못함)")
    for no, line in outside:
        prefix = QUOTE_PREFIX.match(line)[0]
        kept.append((no, prefix.count(">"), line[len(prefix) :].rstrip()))

    columns = None
    last_table: tuple[int, bool] | None = None  # 빈 줄만 사이에 둔 직전 표의 (인용 깊이, 행이 |로 시작하는지)
    for i, (no, depth, line) in enumerate(kept):
        text = CODE_OR_WIKILINK.sub("", line)
        for match in CODE_OR_WIKILINK.finditer(line):
            link = match[2]
            if link is None:
                continue
            target, has_section, anchor = re.split(r"[|\\]", link)[0].partition("#")
            target = target.strip()
            if not target and not has_section:
                errors.append(f"{doc}:{no}: wikilink 대상이 비어 있음")
                continue
            path = next((p for p in (target, f"{target}.md") if Path(p).is_file()), None) if target else doc
            if path is None:
                errors.append(f"{doc}:{no}: wikilink 대상 없음: {target}")
            elif has_section and Path(path).suffix == ".md" and not has_anchor(path, anchor):
                errors.append(f"{doc}:{no}: wikilink 절 없음: {target}#{anchor}")
        if UNCLOSED_WIKILINK.search(text):
            errors.append(f"{doc}:{no}: 닫히지 않은 wikilink")

        continues = i > 0 and kept[i - 1][:2] == (no - 1, depth)
        if "|" not in line or not continues or NEW_BLOCK.match(line):
            columns = None
        if i > 0 and kept[i - 1][0] != no - 1:
            last_table = None
        if "|" not in line:
            if line:
                last_table = None
            continue
        if columns is None:
            following = kept[i + 1] if i + 1 < len(kept) else (0, 0, "")
            if following[:2] == (no + 1, depth) and "|" in following[2] and DELIMITER.fullmatch(following[2]):
                columns = column_count(LIST_MARKER.sub("", line, count=1) if LIST_MARKER.match(line) else line)
            elif (
                line.startswith("|")
                and following[:2] == (no + 1, depth)
                and following[2].startswith("|")
                and not (continues and kept[i - 1][2].startswith("|"))
            ):
                errors.append(f"{doc}:{no}: 표 구분선 없음")
            elif last_table and last_table[0] == depth and (line.startswith("|") or (not last_table[1] and not NEW_BLOCK.match(line) and PIPE.search(text))):
                errors.append(f"{doc}:{no}: 빈 줄로 표에서 끊긴 행")
        elif column_count(line) != columns:
            errors.append(f"{doc}:{no}: 표 열 수 {column_count(line)}개 (머리글 {columns}개)")
        last_table = (depth, line.startswith("|")) if columns is not None else None
    return errors


def added_lines(doc: str, lines: list[str], before: Path) -> list[tuple[int, str]]:
    old = before / doc
    if not old.exists():
        return list(enumerate(lines, start=1))
    matcher = difflib.SequenceMatcher(None, read(old).splitlines(), lines, autojunk=False)
    return [
        (j + 1, lines[j])
        for tag, _, _, j1, j2 in matcher.get_opcodes()
        if tag in ("insert", "replace")
        for j in range(j1, j2)
    ]


def numbers(pattern: re.Pattern[str], text: str) -> list[Decimal]:
    text = THOUSANDS.sub(lambda m: m[0].replace(",", ""), text)
    return [Decimal(re.sub(r"[$€£]", "", n).replace("−", "-")) for n in pattern.findall(text)]


def without_labels(text: str) -> str:
    """수치가 아닌 URL, 파일 경로의 버전, 절 번호, 모델 버전을 뺀다. wikilink는 표시 이름만 남긴다."""
    text = WIKILINK_PATH.sub(lambda m: m[1] or " ", URL.sub("", text))
    return MODEL_VERSION.sub(" ", SECTION_REF.sub(" ", text))


def evidence_values(paths: list[str]) -> set[Decimal]:
    values: set[Decimal] = set()
    for path in paths:
        if path.endswith("-frontier.csv"):
            try:
                settings = [s for b in load(path) for s in b.settings]
            except (OSError, ValueError) as e:
                raise InputError(f"{path}: {e}") from e
            values.update(Decimal(str(v)) for s in settings for v in (s.score, s.cost, s.ci) if v is not None)
            continue
        text = read(path)
        if Path(path).suffix.lower() == ".csv":
            try:
                cells = [cell for row in csv.reader(text.splitlines(keepends=True)) for cell in row]
            except csv.Error as e:
                raise InputError(f"{path}: {e}") from e
        else:
            cells = [text]
        for cell in cells:
            values.update(numbers(NUMBER, without_labels(cell)))
    return values


def round_all(values: set[Decimal], exponent: int) -> set[Decimal]:
    with localcontext() as context:
        # 게시물 ID처럼 긴 정수도 문서 수치의 자릿수로 반올림할 수 있게 정밀도를 맞춘다
        context.prec = max([context.prec, *(v.adjusted() - exponent + 2 for v in values)])
        unit = Decimal(1).scaleb(exponent)
        return {v.quantize(unit, rounding=ROUND_HALF_UP) for v in values}


def missing_decimals(added: list[tuple[str, int, str]], values: set[Decimal]) -> list[str]:
    rounded: dict[int, set[Decimal]] = {}
    missing = []
    for doc, no, line in added:
        for value in numbers(DECIMAL, without_labels(line)):
            exponent = value.as_tuple().exponent
            if exponent not in rounded:
                rounded[exponent] = round_all(values, exponent)
            if value not in rounded[exponent]:
                missing.append(f"{doc}:{no}: {value}")
    return missing


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("docs", nargs="+")
    parser.add_argument("--before", type=Path)
    parser.add_argument("--evidence", nargs="+", default=[])
    args = parser.parse_args()
    if bool(args.before) != bool(args.evidence):
        parser.error("--before와 --evidence는 함께 지정한다")
    if args.before and not args.before.is_dir():
        parser.error(f"편집 전 사본 디렉터리가 없다: {args.before}")
    if any(Path(d).is_absolute() for d in args.docs):
        parser.error("문서는 저장소 루트 기준 상대 경로로 지정한다")

    try:
        contents = {doc: read(doc).splitlines() for doc in args.docs}
        errors = [e for doc, lines in contents.items() for e in structure_errors(doc, lines)]
        missing = None
        if args.before:
            added = [(doc, no, s) for doc, lines in contents.items() for no, s in added_lines(doc, lines, args.before)]
            missing = missing_decimals(added, evidence_values(args.evidence))
    except InputError as e:
        print(f"입력 오류: {e}", file=sys.stderr)
        return 2

    print("\n".join(errors) if errors else "문서 구조 오류 없음")
    if missing is not None:
        print("\n".join([f"\n근거 파일에서 찾지 못한 추가 수치 {len(missing)}개", *missing]))
    return 1 if errors else 0


if __name__ == "__main__":
    sys.exit(main())
