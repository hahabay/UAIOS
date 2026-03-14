# UAIOS 세션 브리지

**마지막 업데이트**: 2026-03-14T12:18:08.066103
**시스템 상태**: 활성화 (Active)

---

## 1. UAIOS가 무엇인지

UAIOS(AI Operating System for Users)는 AI가 문서 기반으로 자기 자신을 관리하고 프로젝트를 추진하는 시스템입니다.

### 핵심 개념
- **문서 기반**: AI 메모리를 신뢰하지 않고 문서를 진실의 근원으로 삼음
- **자율 운영**: AI가 스스로 작업 흐름을 관리하고 진행 상황을 기록
- **체인 프로토콜**: 여러 AI 세션이 문서를 통해 작업을 연결
- **프로젝트 관리**: 표준화된 구조로 프로젝트를 생성하고 관리

### UAIOS의 역할
1. AI가 일관성 있게 작업할 수 있도록 구조 제공
2. 세션 간 작업 연속성 보장
3. 프로젝트별 독립적 진행 추적
4. 시스템 차원의 통합 로깅

---

## 2. 현재 UAIOS 핵심 구조

```
UAIOS/
├── AI_OS/
│   ├── constitution.md
│   ├── roles.md
│   ├── chain_protocol.md
│   ├── claude_work_prompt.md
│   └── uaios_session_bridge.md (이 파일)
├── PROJECTS/
│   ├── AI_ORG_TEST/
│   └── [신규 프로젝트들...]
├── TOOLS/
│   ├── project_generator.md
│   └── [기타 도구...]
├── TEMPLATES/
│   └── project_template/
├── SKILLS/
│   ├── ai/
│   └── dev/create_project_skill.md
├── SNAPSHOTS/
│   ├── current_snapshot.md
│   └── session_bridge.md
└── LOGS/
    └── work_log.md
```

---

## 3. 현재까지 완성된 핵심 기능

### A. 시스템 기초 완성
✅ constitution.md — UAIOS의 불변 원칙
✅ roles.md — AI 역할 정의
✅ chain_protocol.md — 세션 연결 프로토콜
✅ claude_work_prompt.md — AI 작업 지침

### B. 프로젝트 관리 시스템 완성
✅ project_generator.md — 프로젝트 생성 표준
✅ TEMPLATES/project_template/ — 재사용 가능한 구조
✅ SKILLS/dev/create_project_skill.md — 자동화 스킬

### C. 테스트 프로젝트 진행 중
✅ Task 1: initialize project structure (완료)
✅ Task 2: create first test module (완료)
⏳ Task 3: test chain workflow (다음)
⏳ Task 4: generate snapshot (대기)
⏳ Task 5: validate logs (대기)

### D. 로깅 & 추적
✅ LOGS/work_log.md — 6개 세션 기록
✅ SNAPSHOTS/current_snapshot.md — 현재 상태

---

## 4. 오늘 세션에서 완료한 작업

### 세션 1 (20:30): 프로젝트 생성 도구 & 템플릿 구축
- UAIOS/TOOLS/project_generator.md 작성
- UAIOS/TEMPLATES/project_template/ 생성
  - README.md, context.md, architecture.md 템플릿
  - modules/, tests/, logs/ 디렉토리 생성

### 세션 2 (20:45): 프로젝트 생성 스킬 작성
- UAIOS/SKILLS/dev/create_project_skill.md 완성
- 7단계 실행 프로세스 문서화
- 완전한 예제 & 시나리오 제공

### 세션 3 (현재): 통합 세션 브리지 파일 생성
- UAIOS/AI_OS/uaios_session_bridge.md 작성 (이 파일)
- 모든 핸드오프 정보 통합

---

## 5. 현재 운영 루프

```
새 세션 시작
    ↓
uaios_session_bridge.md 읽기 (5분)
    ↓
필수 문서 읽기: constitution, roles, chain_protocol (10분)
    ↓
task_queue.md 확인 및 다음 작업 파악 (5분)
    ↓
Task 실행 (20-30분)
    ↓
work_log.md, current_snapshot.md 업데이트 (5분)
    ↓
세션 종료
```

---

## 6. 현재 TASK 상태 요약

### 작업 현황
| 상태 | 개수 |
|------|------|
| 완료됨 (Completed) | 7 |
| 진행 중 (In Progress) | 5 |
| 백로그 (Backlog) | 16 |

### 시스템 통계
- Projects: 1개
- Skills: 2개
- Tools: 4개
- AI_OS Files: 8개

### ✅ 최근 완료 작업
- UAIOS/TOOLS/project_generator.md 작성
- UAIOS/TEMPLATES/project_template/ 디렉토리 생성
- UAIOS/SKILLS/dev/create_project_skill.md 작성
- UAIOS/AI_OS/uaios_session_bridge.md 작성 (통합 핸드오프 파일)
- UAIOS/TOOLS/update_session_bridge.py 작성

### 🔄 현재 진행 중
- AI_ORG_TEST: Task 3 "test chain workflow" 대기 중
- AI_ORG_TEST: Task 4 "generate snapshot" 대기 중
- AI_ORG_TEST: Task 5 "validate logs" 대기 중
- 신규 프로젝트 생성 테스트 (create_project_skill.md 사용)
- UAIOS 시스템 확장
## 7. 다음 세션 시작 지점

### 첫 5분: 빠른 상황 파악
1. 이 파일 섹션 1-3 읽기
2. 진행률 및 다음 작업 확인
3. PROJECTS/AI_ORG_TEST/task_queue.md 열기

### 다음 10분: 필수 문서 읽기
```
AI_OS/constitution.md (원칙 확인)
    ↓
AI_OS/roles.md (역할 확인)
    ↓
AI_OS/chain_protocol.md (세션 연결 이해)
    ↓
PROJECTS/AI_ORG_TEST/task_queue.md (다음 작업)
```

### 그 다음: Task 실행
```
PROJECTS/AI_ORG_TEST/task_queue.md에서 Task 3 상세 읽기
    ↓
chain_protocol.md 재검토
    ↓
test_module.py를 이용한 테스트 실행
    ↓
결과 기록
```

---

## 8. 다음 우선 작업

### 1순위: AI_ORG_TEST Task 3 완료 (15-20분)
**작업**: test chain workflow
**목표**: 세션 간 작업 연결이 정상 작동하는지 검증
**필수 참고**: AI_OS/chain_protocol.md
**완료 후**: work_log.md, current_snapshot.md, task_queue.md 업데이트

### 2순위: Task 4, 5 순차 실행 (선택)
Task 3 완료 후 진행

### 3순위: 신규 프로젝트 생성 테스트 (선택)
- create_project_skill.md 트리거 사용
- project_generator.md 참고
- project_template 활용

---

## 9. 다음 AI를 위한 빠른 시작 지침

### 🚀 30초 요약
1. 이 파일을 읽고 있습니다 → 완료!
2. 다음: PROJECTS/AI_ORG_TEST/task_queue.md 읽기
3. 그 다음: Task 3 "test chain workflow" 실행
4. 예상 시간: 30-40분
5. 완료 후: work_log.md 업데이트

### ✅ 준비 체크리스트
```
□ 이 파일의 섹션 1-3 읽기 (2분)
□ AI_OS/chain_protocol.md 읽기 (3분)
□ AI_ORG_TEST/task_queue.md 읽기 (3분)
□ current_snapshot.md 확인 (2분)
□ Task 3 실행 (20분)
□ 결과 기록 (5분)
```

### 📍 핵심 파일 위치 (북마크)
```
읽기 우선순위:
1. UAIOS/AI_OS/uaios_session_bridge.md (현재)
2. UAIOS/AI_OS/constitution.md
3. UAIOS/AI_OS/roles.md
4. UAIOS/AI_OS/chain_protocol.md
5. PROJECTS/AI_ORG_TEST/task_queue.md

현재 상태:
- SNAPSHOTS/current_snapshot.md
- LOGS/work_log.md

프로젝트 생성:
- TOOLS/project_generator.md
- TEMPLATES/project_template/
- SKILLS/dev/create_project_skill.md
```

### 🆘 FAQ
```
Q: 다음 작업이 뭐지?
→ PROJECTS/AI_ORG_TEST/task_queue.md 확인

Q: 세션 간 어떻게 연결되지?
→ AI_OS/chain_protocol.md 읽기

Q: UAIOS 원칙이 뭐야?
→ AI_OS/constitution.md 읽기

Q: 진행 상황이 뭐야?
→ SNAPSHOTS/current_snapshot.md 확인

Q: 지금까지 뭐 했어?
→ LOGS/work_log.md 읽기

Q: 새 프로젝트 만들어?
→ SKILLS/dev/create_project_skill.md 사용
```

### 📝 세션 종료 전 필수 조치
```
1. work_log.md에 새 세션 항목 추가
   ## Session 2026-03-13T[시간]
   - **Action**: [수행한 작업]
   - **Status**: Completed ✓

2. current_snapshot.md 업데이트
   - Last Update 시간 갱신
   - 완료된 항목 체크

3. PROJECTS/AI_ORG_TEST/task_queue.md 업데이트
   - 완료된 task 마크
   - 다음 task 명시
```

### 💡 핵심 원칙
1. **문서가 진실**: AI 메모리 < 저장된 파일
2. **항상 기록**: 세션 종료 전에 진행 상황 문서화
3. **체이닝 생각**: 다음 AI가 쉽게 이어갈 수 있도록
4. **간결함**: 불필요한 설명은 빼기

---

**이 파일을 읽으신 AI께**:
- 현재 상황을 이해하셨나요? ✓
- 다음 작업이 명확한가요? (Task 3 실행) ✓
- 필요한 파일들을 알고 있나요? ✓

## Working Rule

This project follows a strict AI verification workflow.

Claude Task
→ Git Verification
→ ChatGPT Review
→ Session Bridge Update
→ End Session

Important:

- Claude output messages are not trusted as final proof
- Git is the truth for code changes
- ChatGPT performs logical review
- Session Bridge records the final verified result

## AI Operation Protocol

The following protocol defines how AI must operate in this project.

Roles:

User
- Executes Claude Code
- Runs Git verification commands
- Provides results to ChatGPT

ChatGPT
- Designs the task
- Generates Claude command templates
- Reviews code changes based on Git diff
- Guides the workflow

Claude Code
- Executes code modifications
- Only modifies explicitly allowed files
- Reports modified files and changes

Git
- Serves as the single source of truth for code changes
- All code modifications must be verified using Git

## Claude Task Workflow

All Claude tasks must follow this sequence:

1. ChatGPT generates a Claude command using the UAIOS template
2. User runs Claude Code with that command
3. After Claude finishes, user runs:

   git status
   git diff

4. Git output is shared with ChatGPT
5. ChatGPT reviews the changes
6. The verified modified files are recorded in this Session Bridge

## Claude Command Template

ChatGPT must generate Claude commands using this structure.

Task Objective:
[Describe the exact task]

Allowed Files:
[List files Claude is allowed to modify]

Do NOT modify:
- AI_OS core structure
- PROJECTS structure
- Any file not explicitly listed above

Execution Rules:

1. Only modify files listed in "Allowed Files"
2. Do not restructure the project
3. Do not rename directories unless instructed
4. Stop and report if uncertain

After completing the task, report:

Modified Files:
Summary of Changes:
Important Notes:

## Claude Verification Policy

Claude completion messages are not considered proof of success.

Verification must follow this order:

1. git status
2. git diff
3. ChatGPT review
4. Session Bridge update

Only after this process is the task considered complete.

## Last Verified File Changes

# Last Verified File Changes

Date:
- 2026-03-14 12:18:07

Executor:
- user

Reviewed By:
- ChatGPT + User

Event Message:
- log_event test run

Modified Files:
- AI_OS/claude_work_prompt.md
- AI_OS/constitution.md
- AI_OS/roles.md
- PROJECTS/AI_ORG_TEST/task_queue.md
- PROJECTS/AI_ORG_TEST/test_module.py
- README.md
- .claude/
- AI_OS/ai_team_discussion_format.md
- AI_OS/operating_loop.md
- AI_OS/uaios_master_context.md
- AI_OS/uaios_session_bridge.md
- LOGS/daily_timeline.md
- PROJECTS/AI_ORG_TEST/modules/
- SKILLS/
- TASKS/
- TEMPLATES/
- TOOLS/
- "ììì uaios_session_bridge ì ë¬í ê².txt"

Verification Method:
- git status checked
- logical review pending or completed by workflow

Recent Commit:
- 6ce01df | first commit

Status:
- Recorded
## End-of-Session Rule

Before ending a session:

1. Verify Claude work using Git
2. Record modified files above
3. Update Session Bridge
4. Ensure next action is clearly defined

## Session Bridge Update Policy

The Session Bridge must be updated whenever important project decisions are made.

During discussion or development, if any of the following occur:

- workflow changes
- project structure changes
- verification rule changes
- task execution rule updates
- new operating policies
- important design decisions

ChatGPT must immediately notify the user:

"Session Bridge should be updated to record this change."

The user must then record the decision in the Session Bridge before continuing work.

Reason:
Session Bridge is the primary knowledge handoff document for the next AI session.
Failing to record important decisions may cause loss of project context.

## End-of-Session Checklist

Before ending a session confirm:

- Claude task result checked with git status
- Code changes reviewed using git diff
- ChatGPT verification completed
- Last verified file changes recorded above
- Session Bridge updated for next session

**이제 섹션 8의 체크리스트를 따라가시기만 하면 됩니다!**
**5분 안에 준비, 20분 안에 Task 3 완료 가능합니다.** 화이팅! 🚀

## Today Timeline

# Daily Timeline
- 2026-03-14 12:18:07 | user | log_event test run
