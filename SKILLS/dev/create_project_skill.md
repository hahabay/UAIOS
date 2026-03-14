# Create Project Skill

Purpose

Create a new project inside the UAIOS platform using the standard template.


--------------------------------------------------

When To Use

Use this skill when starting any new development project.

Examples:

- trading_bot
- market_scanner
- ai_assistant
- dashboard
- automation_tool


--------------------------------------------------

Project Name Rule

Project names must use **snake_case**.

Examples:

trading_bot  
market_scanner  
ai_sales_assistant


--------------------------------------------------

Required Input

project_name


Example:

project_name = trading_bot


--------------------------------------------------

Execution Flow

Step 1

Read project generator rules.

File:

TOOLS/project_generator.md


Step 2

Create a new project directory.

Location:

PROJECTS/<project_name>


Step 3

Copy the template structure.

Source:

TEMPLATES/project_template


Step 4

Update the core project files.

Files:

README.md  
context.md  
architecture.md

Replace placeholders with the project name and purpose.


Step 5

Verify project structure.

Expected structure:

PROJECTS/<project_name>

README.md  
context.md  
architecture.md  

modules/  
tests/  
logs/


--------------------------------------------------

Post Creation Tasks

After creating the project:

Update system files:

SNAPSHOTS/current_snapshot.md  
LOGS/work_log.md  

Move related tasks to:

TASKS/completed.md


--------------------------------------------------

Important Rules

Always use the template structure.

Do not manually create project structures.

Keep projects modular and simple.


--------------------------------------------------

Example

Create project:

project_name = trading_bot


Result:

PROJECTS/trading_bot
├ README.md
├ context.md
├ architecture.md
├ modules/
├ tests/
└ logs/