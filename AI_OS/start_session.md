# UAIOS Session Start Routine

Purpose:
Provide a consistent workflow for starting a development session.

---

# 1. Read Session Bridge (Context)

Read:

AI_OS/uaios_session_bridge.md

Goal:
Understand current system status and next tasks.

Estimated Time: 3 minutes

---

# 2. Check Git State

Run:

git status

Optional:

git log -5

Goal:
Understand current code state before making changes.

---

# 3. Review Today's Plan

Open:

TASKS/today_plan.md

Confirm:

- Today's main objective
- Planned tasks
- Optional tasks

---

# 4. Start Work

During work:

When an important event occurs run:

python TOOLS/log_event.py --source chatgpt --message "Describe event"

Examples:

python TOOLS/log_event.py --source chatgpt --message "Workflow rule updated"

python TOOLS/log_event.py --source claude --message "Claude finished session bridge update"

---

# 5. After Claude Task

Run verification:

git status
git diff

Then record event:

python TOOLS/log_event.py --source claude --message "Claude task completed"

---

# 6. End Session

Before stopping work:

Run:

python TOOLS/log_event.py --source user --message "Session end"

Confirm:

- Timeline updated
- Last verified changes recorded
- Session bridge updated