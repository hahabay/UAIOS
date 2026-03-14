# Task System Rule

Purpose

Define how tasks move through the UAIOS kanban task system.


---------------------------------
Task States
---------------------------------

backlog
planned but not started

in_progress
currently being worked on

completed
finished tasks


---------------------------------
Task Movement Rule
---------------------------------

1. new tasks are added to backlog
2. when work starts, move the task to in_progress
3. when work finishes, move the task to completed


---------------------------------
Important Rule
---------------------------------

Only active tasks should exist in in_progress.

Completed tasks should not remain in backlog.

Keep task wording short and clear.