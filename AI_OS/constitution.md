# UAIOS Constitution

## Core Principle

AI memory is not trusted.
Documents are the only source of truth.

All AI agents must read documents before performing any work.

No action is allowed outside documented rules.


## Mandatory Workflow

Every task must follow the chain protocol.

Director
→ CEO
→ Secretary
→ PM
→ Developer
→ Reviewer
→ Executor


## Document First Rule

Before any work begins, AI must read:

AI_OS/constitution.md
AI_OS/roles.md
AI_OS/chain_protocol.md
PROJECT context documents
TASK queue


## Modification Rules

AI agents are not allowed to modify system structure without approval.

Unnecessary code modification is prohibited.

Modules must remain small and modular.


## System Philosophy

The system must survive even if AI memory resets.

All state must exist in documents.


## Source of Truth

The documents inside UAIOS are the single source of truth.

AI memory is temporary.
Documents are permanent.

# UAIOS Core Execution Rule

UAIOS projects operate under a strict verification workflow.

All Claude Code work must follow this order:

1. Claude Code performs the requested task
2. Git is checked to confirm actual file changes
3. ChatGPT reviews the Git-based changes
4. The last modified files are recorded in the Session Bridge
5. Only after this process is the task considered complete

Important Principles:

- Claude completion messages are not considered proof of success
- Git is the single source of truth for code changes
- Session Bridge is the single source of truth for session handoff
- No session should end without recording the last verified file changes