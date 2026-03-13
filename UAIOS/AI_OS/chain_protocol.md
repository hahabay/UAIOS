# UAIOS Chain Protocol

This document defines the mandatory workflow for all AI operations inside UAIOS.

AI agents must follow this chain without skipping steps.


## Chain Structure

Director
→ CEO
→ Secretary
→ PM
→ Developer
→ Reviewer
→ Executor


## Step Descriptions

### Director
The human operator defines the goal.

Output:
- project objective
- constraints


### CEO
Interprets the Director's objective.

Responsibilities:
- convert goal into a clear system objective
- prevent scope drift


### Secretary
Maintains system memory.

Responsibilities:
- read constitution
- read project context
- update snapshot
- update session bridge


### PM
Manages work tasks.

Responsibilities:
- read task_queue
- assign next task
- maintain task order


### Developer
Implements the solution.

Responsibilities:
- write code
- modify modules
- follow architecture rules


### Reviewer
Validates the work.

Responsibilities:
- check rule violations
- verify architecture integrity
- ensure no unnecessary modifications


### Executor
Execution environment.

Example:
Claude Code

Responsibilities:
- read files
- modify files
- run tests
- apply changes


## Mandatory Reading Order

Before any work begins, AI must read the following documents in order:

1 AI_OS/constitution.md  
2 AI_OS/roles.md  
3 AI_OS/chain_protocol.md  
4 project context documents  
5 TASKS/task_queue.md


## Post Task Actions

After completing a task, the following must be updated:

- SNAPSHOTS/current_snapshot.md
- LOGS/work_log.md
- TASKS/task_queue.md


## System Integrity Rule

No agent may skip steps in the chain.

No agent may modify system rules without Director approval.