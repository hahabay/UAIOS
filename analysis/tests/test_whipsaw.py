"""회귀 테스트 (합성 데이터로 로직만 검증 — 실데이터 검증 아님).

실제 KOSPI/KOSDAQ 데이터로 7/16=WHIPSAW, 4/13=NEUTRAL 확인은 이 저장소에
데이터가 없어 수행할 수 없다. 로컬(미니PC)에서 ka20006/data/ 실데이터로
반드시 재검증해야 한다 (큐 #22 절대 규칙: 검증 없는 완료 선언 금지).
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from regime_whipsaw import is_whipsaw, resolve_regime, WHIPSAW_LOOKBACK_DAYS
from whipsaw_stats import Bar, daily_pct_changes, gap_intraday_correlation, reversal_percentile, reversal_count


def test_is_whipsaw_true_on_alternating_big_moves():
    # +4, -4, +4, -4, +4 : 5일 모두 3%p 이상, 부호반전 4회
    changes = [4.0, -4.0, 4.0, -4.0, 4.0]
    assert is_whipsaw(changes) is True


def test_is_whipsaw_false_when_not_enough_big_move_days():
    # 3%p 이상인 날이 2일 뿐 (기준 3일 미달)
    changes = [4.0, -4.0, 0.5, 0.3, -0.2]
    assert is_whipsaw(changes) is False


def test_is_whipsaw_false_when_no_reversals_same_direction():
    # 큰 변동이지만 전부 같은 방향 -> 반전 0회
    changes = [4.0, 5.0, 3.5, 0.1, 0.2]
    assert is_whipsaw(changes) is False


def test_is_whipsaw_false_on_calm_period():
    # 4/13 유사 평온기 가정: 등락폭이 모두 작음
    changes = [0.3, -0.2, 0.4, -0.1, 0.2]
    assert is_whipsaw(changes) is False


def test_is_whipsaw_false_when_insufficient_history():
    assert is_whipsaw([4.0, -4.0]) is False


def test_resolve_regime_whipsaw_overrides_base():
    changes = [4.0, -4.0, 4.0, -4.0, 4.0]
    assert resolve_regime(changes, base_regime="HOT") == "WHIPSAW"


def test_resolve_regime_falls_back_to_base_when_not_whipsaw():
    changes = [0.3, -0.2, 0.4, -0.1, 0.2]
    assert resolve_regime(changes, base_regime="NEUTRAL") == "NEUTRAL"


def _make_bars(closes, opens=None):
    opens = opens or closes
    return [Bar(date=f"2026-01-{i+1:02d}", open=o, close=c) for i, (o, c) in enumerate(zip(opens, closes))]


def test_daily_pct_changes_basic():
    bars = _make_bars([100, 103, 100])
    changes = daily_pct_changes(bars)
    assert len(changes) == 2
    assert round(changes[0], 2) == 3.0
    assert round(changes[1], 2) == round((100 - 103) / 103 * 100, 2)


def test_reversal_count_ignores_flat_days():
    assert reversal_count([1, -1, 0, 1]) == 2  # +->-, then flat is skipped, then -(prev)->+ counts


def test_reversal_percentile_shape():
    changes = [1, -1, 1, -1, 1, -1, 1, -1, 1, -1, 0.5, 0.5]
    result = reversal_percentile(changes, window=10)
    assert result["window_days"] == 10
    assert result["current_reversal_count"] >= 0
    assert result["historical_window_count"] == len(changes) - 10 + 1


def test_gap_intraday_correlation_gap_down_recovery():
    # 시가 갭다운 후 장중 회복하는 합성 케이스
    bars = [
        Bar(date="2026-01-01", open=100, close=100),
        Bar(date="2026-01-02", open=97, close=99),  # 갭다운(-3%) 후 장중회복(+2.06%)
        Bar(date="2026-01-03", open=101, close=99),  # 갭업(+2.02%) 후 장중반납(-1.98%)
    ]
    result = gap_intraday_correlation(bars)
    assert result["gap_down_days"] == 1
    assert result["gap_down_then_recovered"] == 1
    assert result["gap_up_days"] == 1
    assert result["gap_up_then_given_back"] == 1


if __name__ == "__main__":
    import inspect

    failures = []
    tests = [f for name, f in list(globals().items()) if name.startswith("test_") and inspect.isfunction(f)]
    for t in tests:
        try:
            t()
            print(f"PASS {t.__name__}")
        except AssertionError as e:
            failures.append(t.__name__)
            print(f"FAIL {t.__name__}: {e}")
    print(f"\n{len(tests) - len(failures)}/{len(tests)} passed")
    if failures:
        raise SystemExit(1)
