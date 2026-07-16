#!/usr/bin/env python3
"""WHIPSAW 국면 통계 분석 스크립트 (작업 큐 #22).

목적: 최근 장세(일간 +-5~6% 부호 반전 반복)가 통계적으로 어떤 패턴인지
저장된 지수 일봉으로 검증한다. 이 스크립트는 분석 전용이며 매매 판단이나
자동매매 로직을 포함하지 않는다. 해석은 하지 않고 수치만 표로 출력한다.

입력 형식 (CSV, 헤더 필수): date,open,close
  - date: YYYY-MM-DD, 오름차순 정렬
  - open, close: 숫자

주의(로컬 실행 필요): 이 리포지토리에는 ka20006 연동 코드나 저장된
KOSPI/KOSDAQ 일봉 데이터가 없다. 실제 서버/미니PC 환경에서는 기존 조회
모듈로 130개 일봉을 CSV로 저장한 뒤 --csv 인자로 넘겨 실행한다.

사용 예:
    python whipsaw_stats.py --csv data/kospi_daily.csv --name KOSPI
    python whipsaw_stats.py --csv data/kosdaq_daily.csv --name KOSDAQ
"""
from __future__ import annotations

import argparse
import csv
import statistics
from dataclasses import dataclass

BIG_MOVE_THRESHOLD_PCT = 3.0
RECENT_WINDOW_DAYS = 20
REVERSAL_WINDOW_DAYS = 10


@dataclass
class Bar:
    date: str
    open: float
    close: float


def load_bars(csv_path: str) -> list[Bar]:
    bars: list[Bar] = []
    with open(csv_path, newline="", encoding="utf-8") as f:
        reader = csv.DictReader(f)
        for row in reader:
            bars.append(Bar(date=row["date"], open=float(row["open"]), close=float(row["close"])))
    bars.sort(key=lambda b: b.date)
    if len(bars) < 12:
        raise ValueError(f"일봉 데이터가 너무 적습니다 ({len(bars)}개) — 최소 12개 필요")
    return bars


def daily_pct_changes(bars: list[Bar]) -> list[float]:
    """전일 종가 대비 당일 종가 등락률(%). bars[0]에는 대응하는 값이 없다."""
    return [
        (bars[i].close - bars[i - 1].close) / bars[i - 1].close * 100
        for i in range(1, len(bars))
    ]


def gap_pct_changes(bars: list[Bar]) -> list[float]:
    """전일 종가 대비 당일 시가 등락률(%) — '갭'. bars[0]에는 대응하는 값이 없다."""
    return [
        (bars[i].open - bars[i - 1].close) / bars[i - 1].close * 100
        for i in range(1, len(bars))
    ]


def intraday_pct_changes(bars: list[Bar]) -> list[float]:
    """당일 시가 대비 당일 종가 등락률(%) — '장중'."""
    return [(b.close - b.open) / b.open * 100 for b in bars[1:]]


def _sign(x: float) -> int:
    if x > 0:
        return 1
    if x < 0:
        return -1
    return 0


def next_day_direction_stats(bars: list[Bar], changes: list[float], threshold: float) -> dict:
    """(a) 당일 |등락| >= threshold 인 날의 익일 방향 통계.

    changes[i]는 bars[i+1] 날짜의 등락률에 대응한다 (changes 길이 = len(bars)-1).
    익일 통계를 계산하려면 changes[i+1]이 존재해야 하므로 마지막 날은 제외한다.
    """
    continuation = 0
    reversal = 0
    flat = 0
    next_day_changes: list[float] = []
    dates: list[str] = []
    for i in range(len(changes) - 1):
        if abs(changes[i]) < threshold:
            continue
        today_sign = _sign(changes[i])
        next_change = changes[i + 1]
        next_day_changes.append(next_change)
        dates.append(bars[i + 2].date)
        next_sign = _sign(next_change)
        if next_sign == 0:
            flat += 1
        elif next_sign == today_sign:
            continuation += 1
        else:
            reversal += 1
    n = continuation + reversal + flat
    return {
        "n_qualifying_days": n,
        "continuation": continuation,
        "reversal": reversal,
        "flat": flat,
        "continuation_ratio": (continuation / n) if n else None,
        "reversal_ratio": (reversal / n) if n else None,
        "avg_next_day_change_pct": (statistics.fmean(next_day_changes) if next_day_changes else None),
        "qualifying_dates": dates,
    }


def gap_intraday_correlation(bars: list[Bar]) -> dict:
    """(b) 갭(시가 등락) 부호와 장중(시가->종가) 부호의 관계.

    gap-down -> 장중 회복(intraday>0) 비율, gap-up -> 장중 반납(intraday<0) 비율,
    그리고 gap%/intraday% 의 피어슨 상관계수를 함께 보고한다.
    """
    gaps = gap_pct_changes(bars)
    intraday = intraday_pct_changes(bars)
    # gaps[i]는 bars[i+1]에 대응, intraday[i]는 bars[i+1]에 대응(intraday_pct_changes는 bars[1:] 기준)
    # 두 리스트 모두 인덱스 i가 bars[i+1] 날짜를 가리키므로 그대로 정렬된다.
    n = min(len(gaps), len(intraday))
    gaps = gaps[:n]
    intraday = intraday[:n]

    gap_down_days = [i for i in range(n) if gaps[i] < 0]
    gap_up_days = [i for i in range(n) if gaps[i] > 0]
    recovered = sum(1 for i in gap_down_days if intraday[i] > 0)
    given_back = sum(1 for i in gap_up_days if intraday[i] < 0)

    correlation = None
    if n >= 2 and len(set(gaps)) > 1 and len(set(intraday)) > 1:
        correlation = statistics.correlation(gaps, intraday)

    return {
        "n_days": n,
        "gap_down_days": len(gap_down_days),
        "gap_down_then_recovered": recovered,
        "gap_down_recover_ratio": (recovered / len(gap_down_days)) if gap_down_days else None,
        "gap_up_days": len(gap_up_days),
        "gap_up_then_given_back": given_back,
        "gap_up_giveback_ratio": (given_back / len(gap_up_days)) if gap_up_days else None,
        "pearson_correlation_gap_vs_intraday": correlation,
    }


def reversal_count(changes: list[float]) -> int:
    """주어진 등락률 구간 내 부호 반전 횟수(연속된 날짜 쌍 비교, 0은 반전으로 세지 않음)."""
    count = 0
    prev_sign = None
    for c in changes:
        s = _sign(c)
        if s == 0:
            continue
        if prev_sign is not None and s != prev_sign:
            count += 1
        prev_sign = s
    return count


def reversal_percentile(changes: list[float], window: int) -> dict:
    """(c) 최근 window일 연속 반전 횟수와, 과거 롤링 분포 대비 백분위."""
    if len(changes) < window:
        raise ValueError(f"등락률 데이터가 부족합니다 ({len(changes)}개) — 최소 {window}개 필요")

    current_window = changes[-window:]
    current_count = reversal_count(current_window)

    historical_counts = [
        reversal_count(changes[i : i + window])
        for i in range(0, len(changes) - window + 1)
    ]
    n_hist = len(historical_counts)
    n_le = sum(1 for c in historical_counts if c <= current_count)
    percentile = (n_le / n_hist * 100) if n_hist else None

    return {
        "window_days": window,
        "current_reversal_count": current_count,
        "historical_window_count": n_hist,
        "percentile_of_current_vs_history": percentile,
        "historical_distribution": sorted(historical_counts),
    }


def analyze(bars: list[Bar]) -> dict:
    changes = daily_pct_changes(bars)
    recent_cutoff_index = max(0, len(changes) - RECENT_WINDOW_DAYS)

    full_stats = next_day_direction_stats(bars, changes, BIG_MOVE_THRESHOLD_PCT)
    recent_changes = changes[recent_cutoff_index:]
    recent_bars = bars[recent_cutoff_index:]
    recent_stats = next_day_direction_stats(recent_bars, recent_changes, BIG_MOVE_THRESHOLD_PCT)

    return {
        "n_bars": len(bars),
        "date_range": (bars[0].date, bars[-1].date),
        "a_next_day_direction_full_130": full_stats,
        "a_next_day_direction_recent_20": recent_stats,
        "b_gap_intraday_pattern": gap_intraday_correlation(bars),
        "c_reversal_count": reversal_percentile(changes, REVERSAL_WINDOW_DAYS),
    }


def format_report(name: str, result: dict) -> str:
    lines = []
    lines.append(f"=== {name} WHIPSAW 통계 분석 ({result['date_range'][0]} ~ {result['date_range'][1]}, n={result['n_bars']}) ===")

    lines.append("\n[a] 당일 |등락| >= 3%p 인 날의 익일 방향 통계")
    for label, key in (("최근 130일 전체", "a_next_day_direction_full_130"), ("최근 20일", "a_next_day_direction_recent_20")):
        s = result[key]
        lines.append(
            f"  {label}: 해당일 {s['n_qualifying_days']}건 | "
            f"지속 {s['continuation']} ({_fmt_ratio(s['continuation_ratio'])}) | "
            f"반전 {s['reversal']} ({_fmt_ratio(s['reversal_ratio'])}) | "
            f"보합 {s['flat']} | 평균 익일등락 {_fmt_pct(s['avg_next_day_change_pct'])}"
        )

    b = result["b_gap_intraday_pattern"]
    lines.append("\n[b] 갭(시가등락) -> 장중(시가대비종가) 패턴")
    lines.append(
        f"  갭하락일 {b['gap_down_days']}건 중 장중회복(>0) {b['gap_down_then_recovered']}건 "
        f"({_fmt_ratio(b['gap_down_recover_ratio'])})"
    )
    lines.append(
        f"  갭상승일 {b['gap_up_days']}건 중 장중반납(<0) {b['gap_up_then_given_back']}건 "
        f"({_fmt_ratio(b['gap_up_giveback_ratio'])})"
    )
    lines.append(f"  갭%/장중% 피어슨 상관계수: {_fmt_num(b['pearson_correlation_gap_vs_intraday'])}")

    c = result["c_reversal_count"]
    lines.append(f"\n[c] 최근 {c['window_days']}일 연속 반전 횟수")
    lines.append(f"  현재: {c['current_reversal_count']}회 | 과거 {c['window_days']}일 롤링 분포 대비 백분위: {_fmt_ratio(c['percentile_of_current_vs_history'], scale=1)}")
    lines.append(f"  과거 분포(정렬): {c['historical_distribution']}")

    lines.append("\n(해석 없음 — 수치만 보고. 판단은 검토 단계에서 수행)")
    return "\n".join(lines)


def _fmt_ratio(x, scale=100):
    if x is None:
        return "N/A"
    return f"{x * scale:.1f}%"


def _fmt_pct(x):
    if x is None:
        return "N/A"
    return f"{x:+.2f}%"


def _fmt_num(x):
    if x is None:
        return "N/A"
    return f"{x:.3f}"


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--csv", required=True, help="일봉 CSV 경로 (date,open,close)")
    parser.add_argument("--name", required=True, help="지수 이름 (예: KOSPI, KOSDAQ)")
    args = parser.parse_args()

    bars = load_bars(args.csv)
    result = analyze(bars)
    print(format_report(args.name, result))


if __name__ == "__main__":
    main()
