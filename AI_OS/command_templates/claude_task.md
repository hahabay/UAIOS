# Claude Task Template (Claude 작업 지시 템플릿)

Task Objective (작업 목표)

Describe the task clearly.
(작업 목표를 명확히 설명)

Example:
Implement a new logging feature.

---

Allowed Directories (수정 허용 디렉토리)

Claude may modify only the following directories.

(Claude는 아래 디렉토리만 수정 가능)

TOOLS/  
PROJECTS/  
TASKS/  
LOGS/

---

Protected System Files (수정 금지 파일)

Claude must NOT modify these files.

(Claude는 아래 파일을 수정하면 안됨)

AI_OS/rules.md  
AI_OS/system_status.md  
AI_OS/start_session.md  
AI_OS/uaios_session_bridge.md  
AI_OS/constitution.md  
AI_OS/roles.md  
AI_OS/chain_protocol.md

---

Execution Rules (실행 규칙)

1. Do not restructure the project.  
(프로젝트 구조 변경 금지)

2. Do not modify protected files.  
(보호 파일 수정 금지)

3. Modify only files required for the task.  
(필요한 파일만 수정)

4. Report modified files after completion.  
(작업 후 수정 파일 목록 보고)

---

Completion Report (작업 완료 보고)

After finishing report:

Modified files:

- file1
- file2

Summary of changes.