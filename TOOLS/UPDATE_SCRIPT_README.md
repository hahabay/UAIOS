# UAIOS 세션 브리지 업데이트 스크립트

**파일**: `UAIOS/TOOLS/update_session_bridge.py`
**언어**: Python 3.6+
**용도**: UAIOS 세션 종료 시 자동 상태 업데이트

---

## 📌 목적

세션 종료 시 스크립트를 실행하면:
- UAIOS 현재 상태를 자동으로 감지
- TASKS 디렉토리의 작업 현황 읽기
- `uaios_session_bridge.md` 파일 자동 업데이트
- 타임스탬프 갱신
- 다음 AI 세션이 최신 정보를 바로 볼 수 있도록 준비

---

## 🚀 사용 방법

### 방법 1: UAIOS 루트에서 실행
```bash
cd UAIOS
python3 TOOLS/update_session_bridge.py
```

### 방법 2: 어디서든 실행
```bash
python3 /path/to/UAIOS/TOOLS/update_session_bridge.py
```

### 방법 3: 직접 경로 지정
```bash
python3 UAIOS/TOOLS/update_session_bridge.py
```

---

## 📊 스크립트가 하는 일

### 1. UAIOS 루트 자동 감지
- 현재 디렉토리 또는 상위 디렉토리에서 UAIOS 루트 찾기
- 구조: AI_OS/, PROJECTS/, TASKS/ 등이 있는 디렉토리

### 2. 시스템 상태 수집
```
- Projects: PROJECTS/ 디렉토리의 프로젝트 개수
- Skills: SKILLS/ 디렉토리의 스킬 개수
- Tools: TOOLS/ 마크다운 파일 개수
- AI_OS Files: AI_OS/ 마크다운 파일 개수
```

### 3. TASKS 작업 현황 읽기
```
- completed.md: 완료된 작업 목록
- in_progress.md: 진행 중인 작업 목록
- backlog.md: 향후 작업 목록
```

### 4. uaios_session_bridge.md 업데이트
- 섹션 6 "현재 TASK 상태 요약" 자동 생성
- 최근 업데이트 타임스탬프 갱신
- 완료/진행/백로그 작업 통계 표시

### 5. 콘솔 출력
```
📊 시스템 상태:
   - 완료: X개
   - 진행 중: Y개
   - 백로그: Z개
   - 프로젝트: N개
```

---

## 📁 필요한 파일 구조

스크립트가 정상 작동하려면:

```
UAIOS/
├── AI_OS/
│   └── uaios_session_bridge.md  (수정 대상)
├── TOOLS/
│   └── update_session_bridge.py (이 스크립트)
├── TASKS/
│   ├── completed.md              (완료 작업)
│   ├── in_progress.md            (진행 중)
│   ├── backlog.md                (향후 작업)
│   └── task_system_rule.md       (규칙)
├── PROJECTS/
│   └── [프로젝트들...]
└── SKILLS/, TEMPLATES/, LOGS/ ...
```

### TASKS 파일 형식

**completed.md, in_progress.md, backlog.md**
```markdown
# 제목

## 섹션 제목
- 작업 1
- 작업 2
- 작업 3

## 또 다른 섹션
- 작업 4
```

간단한 마크다운 리스트 형식입니다.
`- ` 또는 `* `로 시작하는 항목이 자동으로 인식됩니다.

---

## 🔧 스크립트 구조

### 주요 클래스: `SessionBridgeUpdater`

**초기화**:
```python
updater = SessionBridgeUpdater()
# 또는
updater = SessionBridgeUpdater(uaios_root="/path/to/UAIOS")
```

**주요 메서드**:
- `read_tasks_state()`: TASKS 디렉토리 읽기
- `get_system_summary()`: 시스템 상태 수집
- `build_updated_section()`: 업데이트된 섹션 생성
- `update_bridge_file()`: 브리지 파일 업데이트

**실행**:
```python
success = updater.update_bridge_file()
```

---

## ✅ 예상 동작

### 성공 시
```
✅ 브리지 파일 업데이트 완료
   파일: /path/to/UAIOS/AI_OS/uaios_session_bridge.md
   시간: 2026-03-14T00:25:52.036522

📊 시스템 상태:
   - 완료: 7
   - 진행 중: 5
   - 백로그: 16
   - 프로젝트: 1개

✅ 업데이트 완료!
```

### 실패 시
```
❌ 브리지 파일을 찾을 수 없습니다: [경로]
❌ 오류 발생: [오류 메시지]
```

---

## 📝 세션 종료 체크리스트

매 세션 종료 전에:

```
□ 작업 완료
□ 코드/문서 수정 완료
□ 로그 기록 완료

□ 작업 상태 갱신:
  - TASKS/completed.md에 완료 항목 추가
  - TASKS/in_progress.md 갱신
  - TASKS/backlog.md 갱신 (필요시)

□ 자동 업데이트 실행:
  python3 TOOLS/update_session_bridge.py

□ 결과 확인:
  - 콘솔 출력 확인
  - uaios_session_bridge.md 타임스탐프 확인

□ 세션 종료
```

---

## 🔄 자동화 가능성

향후 다음과 같이 자동화할 수 있습니다:

### 1. Git Hook으로 자동 실행
```bash
# .git/hooks/pre-commit
python3 TOOLS/update_session_bridge.py
```

### 2. Cron Job으로 주기적 실행
```bash
# 매 시간 자동 실행
0 * * * * cd /path/to/UAIOS && python3 TOOLS/update_session_bridge.py
```

### 3. IDE 통합
- VSCode: Task로 설정
- PyCharm: External Tools로 설정

---

## 🐛 문제 해결

### Q: "UAIOS 루트 디렉토리를 찾을 수 없습니다"
**A**: 스크립트를 UAIOS 내부에서 실행하거나 전체 경로를 지정하세요.
```bash
cd UAIOS
python3 TOOLS/update_session_bridge.py
```

### Q: TASKS 파일이 없습니다
**A**: 다음 구조로 파일을 생성하세요:
```bash
touch TASKS/completed.md
touch TASKS/in_progress.md
touch TASKS/backlog.md
```

### Q: 브리지 파일이 수정되지 않습니다
**A**: 파일 권한 확인:
```bash
chmod 644 AI_OS/uaios_session_bridge.md
```

### Q: 특정 섹션만 업데이트하고 싶습니다
**A**: 스크립트를 수정하여 다른 섹션도 업데이트 로직 추가 가능합니다.

---

## 📚 추가 정보

- **스크립트 작성**: Python 3.6+ (표준 라이브러리만 사용)
- **의존성**: 없음 (내장 라이브러리만 사용)
- **성능**: 매우 빠름 (< 1초)
- **부작용**: 없음 (읽기만 수행, 파일 덮어쓰기 주의)

---

**마지막 갱신**: 2026-03-14
