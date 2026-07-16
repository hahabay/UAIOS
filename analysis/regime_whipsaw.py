"""WHIPSAW 레짐 확장 모듈 (작업 큐 #22).

주의(로컬 통합 필요): 이 리포지토리에는 실제 트레이딩 봇의 regime.py
(기존 DEFENSE/HOT 등 상태 판정 로직)가 존재하지 않는다. 이 모듈은
그 파일에 병합할 수 있도록 독립적으로 작성된 WHIPSAW 판정 로직이며,
로컬(미니PC) 프로젝트의 실제 regime.py에 아래 함수/상수를 이식해야 한다.

정의: 최근 WHIPSAW_LOOKBACK_DAYS일 중
  - |당일등락| >= WHIPSAW_BIG_MOVE_THRESHOLD_PCT 인 날이
    WHIPSAW_MIN_BIG_MOVE_DAYS일 이상 AND
  - 부호 반전이 WHIPSAW_MIN_REVERSALS회 이상
이면 WHIPSAW. DEFENSE/HOT보다 우선순위가 높다(먼저 검사).
"""
from __future__ import annotations

WHIPSAW_LOOKBACK_DAYS = 5
WHIPSAW_BIG_MOVE_THRESHOLD_PCT = 3.0
WHIPSAW_MIN_BIG_MOVE_DAYS = 3
WHIPSAW_MIN_REVERSALS = 2

WHIPSAW_BANNER = "🌀 변동성 폭주 — 양방향 추격 금지, 신규 스윙 보류, 관찰 전용"

# 노션 레짐 select 옵션에 '변동성'이 없을 경우의 폴백 위치 (기존 #16/#17 패턴과 동일)
WHIPSAW_NOTION_SELECT_OPTION = "변동성"
WHIPSAW_NOTION_FALLBACK_FIELD = "비고"


def _sign(x: float) -> int:
    if x > 0:
        return 1
    if x < 0:
        return -1
    return 0


def _reversal_count(changes: list[float]) -> int:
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


def is_whipsaw(recent_daily_pct_changes: list[float]) -> bool:
    """최근 일별 등락률(% , 오래된 순 -> 최근 순)로 WHIPSAW 여부를 판정한다.

    recent_daily_pct_changes의 길이는 WHIPSAW_LOOKBACK_DAYS 이상이어야 하며,
    마지막 WHIPSAW_LOOKBACK_DAYS개만 사용한다.
    """
    if len(recent_daily_pct_changes) < WHIPSAW_LOOKBACK_DAYS:
        return False

    window = recent_daily_pct_changes[-WHIPSAW_LOOKBACK_DAYS:]
    big_move_days = sum(1 for c in window if abs(c) >= WHIPSAW_BIG_MOVE_THRESHOLD_PCT)
    reversals = _reversal_count(window)

    return big_move_days >= WHIPSAW_MIN_BIG_MOVE_DAYS and reversals >= WHIPSAW_MIN_REVERSALS


def resolve_regime(recent_daily_pct_changes: list[float], base_regime: str) -> str:
    """기존 regime.py의 base_regime(DEFENSE/HOT/NEUTRAL 등) 판정 결과에
    WHIPSAW 우선순위를 적용한다. 로컬 regime.py의 최종 판정 직전에 호출한다.

    사용 예 (로컬 regime.py 통합 지점):
        base = compute_base_regime(...)  # 기존 DEFENSE/HOT/NEUTRAL 판정
        final_regime = resolve_regime(recent_changes, base)
    """
    if is_whipsaw(recent_daily_pct_changes):
        return "WHIPSAW"
    return base_regime


def set_regime_field(notion_update_fn, page_id: str, regime: str) -> None:
    """노션 레짐 select에 '변동성' 옵션이 없을 경우 비고로 폴백하는 통합 지점.

    notion_update_fn은 로컬 프로젝트의 기존 노션 업데이트 함수를 그대로 전달받는다
    (예: update_page(page_id, properties={...})). 이 함수 자체는 실제 노션 스키마를
    이 저장소에서 확인할 수 없으므로 폴백 여부를 판단하는 골격만 제공한다 — 로컬에서
    기존 #16/#17 폴백 구현에 맞춰 완성해야 한다.
    """
    raise NotImplementedError(
        "노션 스키마(레짐 select 옵션 목록)를 이 저장소에서 확인할 수 없어 "
        "실제 업데이트 로직은 구현하지 않았다. 로컬 프로젝트의 기존 "
        "#16/#17 폴백 패턴에 맞춰 완성할 것."
    )
