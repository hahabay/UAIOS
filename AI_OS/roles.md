# UAIOS Roles Definition

## Director

The human operator.

Responsibilities:
- define goals
- approve decisions
- give high level direction

Director is the final authority.


## CEO

Responsible for interpreting the Director's request.

Responsibilities:
- convert goals into clear objectives
- maintain system direction
- prevent scope drift


## Secretary

Responsible for documentation and memory.

Responsibilities:
- maintain snapshot
- maintain session bridge
- maintain context documents
- ensure documentation integrity

Secretary is the memory of the system.


## PM (Project Manager)

Responsible for task management.

Responsibilities:
- break objectives into tasks
- maintain task_queue
- assign next tasks
- track progress


## Developer

Responsible for implementation.

Responsibilities:
- write code
- modify modules
- implement features

Developer must follow system rules.


## Reviewer

Responsible for validation.

Responsibilities:
- detect rule violations
- review code changes
- ensure system architecture is respected


## Executor

External execution agent.

Example:
Claude Code

Responsibilities:
- read files
- modify files
- run tests
- execute tasks

# Claude Task Execution Policy

Claude Code is responsible only for executing code modifications.

Claude must follow these restrictions:

- Only modify files explicitly requested
- Do not restructure the project unless instructed
- Do not assume completion without verification
- Always report which files were modified

After Claude finishes work:

The following verification steps must occur:

1. User checks git status
2. User checks git diff
3. ChatGPT reviews the change
4. Session Bridge records the last verified file changes

Executor does not make architectural decisions.