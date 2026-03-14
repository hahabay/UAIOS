# UAIOS Operating Loop

Purpose

This document defines the main operating loop of the UAIOS platform.

UAIOS is an AI-assisted development platform.
It uses AI team discussion, Claude Code execution, and human evaluation to build projects in a structured way.


--------------------------------------------------
1. Core Loop
--------------------------------------------------

Director
→ AI Team Discussion
→ Decision
→ Planning
→ Task System
→ Claude Code Execution
→ AI Team Review
→ Claude Code Revision
→ Human Testing
→ Feedback
→ repeat


--------------------------------------------------
2. Step Details
--------------------------------------------------

Director

The human provides direction.

Examples:
- build a trading bot
- improve UAIOS
- create a scanner
- refactor a module


AI Team Discussion

The AI team discusses the request before execution.

Roles:
- CEO
- PM
- ARCHITECT
- DEVELOPER
- REVIEWER

Goal:
reduce risk and improve direction before implementation.


Decision

The AI team converts discussion into a clear development direction.


Planning

The AI team breaks the direction into tasks and development steps.


Task System

Tasks are managed through the kanban-style task system.

Files:
- TASKS/backlog.md
- TASKS/in_progress.md
- TASKS/completed.md
- TASKS/task_system_rule.md


Claude Code Execution

Claude Code performs the actual file and code modifications in the local project structure.


AI Team Review

The AI team reviews what Claude Code produced.

Focus:
- structure
- correctness
- maintainability
- risk reduction


Claude Code Revision

If review finds issues, Claude Code applies corrections.


Human Testing

The human runs the result and checks whether it behaves as intended.


Feedback

The human gives feedback.
The loop continues until the result is acceptable.


--------------------------------------------------
3. Relationship Between Components
--------------------------------------------------

AI_OS

Stores operating rules, master context, and AI team format.


SKILLS

Stores reusable development procedures.


TASKS

Stores active work flow and progress state.


PROJECTS

Stores actual output projects.


Claude Code

Acts as the execution engine.


Human

Provides goals, judgment, and final validation.


--------------------------------------------------
4. Important Rule
--------------------------------------------------

Do not jump directly from request to coding when the task is large or structural.

Use discussion, decision, planning, and task breakdown first.

Small direct tasks may skip some depth, but major work should follow the full loop.


--------------------------------------------------
5. Current Preferred Mode
--------------------------------------------------

Current preferred mode is semi-automatic.

Meaning:

- the human gives direction
- ChatGPT acts as AI team discussion and review room
- Claude Code executes local file work
- the human tests and validates

This is currently preferred because it is practical, controllable, and stable.


--------------------------------------------------
6. Long-Term Direction
--------------------------------------------------

Over time, UAIOS may evolve to include:

- stronger skill system
- better review loops
- TUI monitoring
- more advanced project generation
- partial automation

However, stability is prioritized over aggressive automation.


--------------------------------------------------
7. Summary
--------------------------------------------------

UAIOS works like an AI development team.

Human gives direction.
AI team discusses and plans.
Claude Code executes.
AI team reviews.
Human validates.

This loop is the foundation of the UAIOS platform.