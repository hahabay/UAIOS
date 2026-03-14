# UAIOS Master Context
(Session Bridge Document)

This file is the primary context bridge for continuing UAIOS work across AI sessions.

Whenever a new AI session begins, this file should be read first to restore full project understanding.


--------------------------------------------------
1. What UAIOS Is
--------------------------------------------------

UAIOS is not a single project.

UAIOS is an AI-assisted development platform designed to build other projects through structured AI collaboration.

Projects such as trading bots, scanners, dashboards, analyzers and automation tools will be created using UAIOS.

UAIOS itself is also an evolving system.


--------------------------------------------------
2. Core Operating Philosophy
--------------------------------------------------

AI memory is not trusted.

Therefore:

documents hold continuity,
AI provides reasoning,
Claude Code executes file changes,
human provides final evaluation.

UAIOS simulates an AI development team rather than a rigid automation pipeline.


--------------------------------------------------
3. Current Development Model
--------------------------------------------------

Director (Human)
↓
AI Team Discussion (ChatGPT)
↓
Claude Code Execution
↓
AI Team Review
↓
Claude Code Revision
↓
Human Testing
↓
Feedback → AI Team


This semi-automatic workflow is currently preferred over full automation.


--------------------------------------------------
4. Roles In The System
--------------------------------------------------

Human (Director)

Responsibilities
- define project goals
- approve decisions
- run and test results
- provide feedback


ChatGPT (AI Team)

Responsibilities
- simulate internal AI team discussion
- define architecture
- generate Claude Code instructions
- review outputs
- guide project direction


Claude Code (Execution Engine)

Responsibilities
- read local files
- create files
- modify code
- apply requested changes
- reflect updates in the UAIOS structure


--------------------------------------------------
5. AI Team Structure
--------------------------------------------------

The AI Team operates with the following roles.

CEO
Defines project direction and prevents drift.

PM
Breaks work into tasks and manages development flow.

ARCHITECT
Designs system structure and module boundaries.

DEVELOPER
Creates implementation instructions for Claude Code.

REVIEWER
Evaluates code quality, risks and improvement points.


Example internal discussion format:

CEO:
goal definition

ARCHITECT:
system design

DEVELOPER:
implementation instructions

REVIEWER:
risk analysis and improvement


--------------------------------------------------
6. UAIOS Directory Structure
--------------------------------------------------

Current structure:

UAIOS
│
├─ AI_OS
│   └─ uaios_master_context.md
│
├─ SKILLS
│
├─ PROJECTS
│
├─ SNAPSHOTS
│
├─ LOGS
│
├─ TASKS
│
└─ TOOLS


Directory meaning:

AI_OS
Core operating rules and system context.

SKILLS
Reusable development skills and procedures.

PROJECTS
Actual projects created using UAIOS.

SNAPSHOTS
System state summaries.

LOGS
Important development history.

TASKS
Current work queue.

TOOLS
Helper scripts and development utilities.


--------------------------------------------------
7. Skill System Direction
--------------------------------------------------

UAIOS will gain reusable skills over time.

Skills represent repeatable development procedures.

Examples:

create_project
create_module
review_code
refactor_module
update_snapshot
task_sync
testing_support
tui_build

Skills will gradually expand as UAIOS evolves.


--------------------------------------------------
8. Session Bridge Concept
--------------------------------------------------

This file functions as a **Session Bridge**.

Whenever a new AI session starts, this file restores the context of UAIOS.

Future AI sessions should read this document before continuing work.


--------------------------------------------------
9. Automatic Context Update Rule
--------------------------------------------------

Because this document represents the system state, it must evolve as UAIOS evolves.

This file should be updated when:

- directory structure changes
- AI team structure changes
- new core skills are added
- workflow rules change
- important architecture decisions occur

Claude Code can be instructed to update this file when structural changes happen.

Example instruction:

"Update UAIOS master context to reflect new structure."


--------------------------------------------------
10. Growth Strategy
--------------------------------------------------

UAIOS evolves gradually.

v1
Base structure + workflow

v2
AI team structure + first skill layer

v3
Improved review loop + task system

v4
TUI and partial automation


UAIOS should grow steadily without unnecessary complexity.


--------------------------------------------------
11. Immediate Next Priorities
--------------------------------------------------

1. Define AI team structure files
2. Build SKILLS layer
3. Create first reusable skills
4. Improve session continuity
5. Use UAIOS to build real projects


--------------------------------------------------
12. Important Design Constraint
--------------------------------------------------

The user prefers:

practical structure
clear workflow
visible progress
low confusion
minimal repeated explanation

UAIOS must remain practical rather than overly complex.


--------------------------------------------------
End of Master Context
--------------------------------------------------