# UAIOS Decision Log (중요 의사결정 기록)

Purpose (목적)

Record important architectural decisions.

(중요한 시스템 결정 기록)

---

Decision 001

Title

Semi-Automatic Development Mode

Description

Full automation is postponed until workflow stability is achieved.

(워크플로 안정화 전까지 완전 자동화는 보류)

Reason

AI-generated code requires verification.

(AI 코드에는 검증이 필요)

Date

2026

---

Decision 002

Title

Git as Source of Truth

Description

All code changes must be validated through Git.

(모든 코드 변경은 Git으로 검증)

Reason

Prevent AI hallucination and incorrect assumptions.

(AI 오류 방지)