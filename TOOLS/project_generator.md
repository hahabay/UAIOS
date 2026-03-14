# Project Generator

## Purpose

The Project Generator defines the standardized process for creating new projects within UAIOS. It ensures consistency, maintainability, and adherence to system architecture across all projects. Every project created in UAIOS must follow this generator's rules and procedures.

## Core Rules

### Rule 1: Project Location
All projects **MUST** be created under the `PROJECTS/` directory.

Directory structure:
```
PROJECTS/
├── PROJECT_NAME_1/
├── PROJECT_NAME_2/
└── PROJECT_NAME_N/
```

No projects are permitted outside this directory. This maintains a single source of truth for all project artifacts.

### Rule 2: Project Template Requirement
All new projects **MUST** use `TEMPLATES/project_template` as their foundation.

The template provides:
- Standardized directory structure
- Required documentation files
- Baseline configuration
- Consistent naming conventions

Do not create projects from scratch. Always copy the template and customize it for your specific project.

## Step-by-Step Project Creation

### Step 1: Prepare Project Metadata
Define before creation:
- **Project Name**: Unique identifier (use SCREAMING_SNAKE_CASE, e.g., `AI_ORG_TEST`)
- **Project Description**: One-line purpose statement
- **Owner/Lead**: Responsible party
- **Expected Duration**: Timeline estimate
- **Key Dependencies**: External systems or resources needed

### Step 2: Copy Project Template
Copy `TEMPLATES/project_template` to `PROJECTS/[PROJECT_NAME]`:

```bash
cp -r TEMPLATES/project_template PROJECTS/[PROJECT_NAME]
```

### Step 3: Customize Core Files
Update the following files in your new project directory:

**README.md**
- Replace `[PROJECT_NAME]` with actual name
- Update description and purpose
- Add relevant links and references

**context.md**
- Define project scope
- List stakeholders
- Specify constraints and assumptions
- Document success criteria

**architecture.md**
- Describe system design
- List components and their responsibilities
- Document data flow and integrations

**task_queue.md**
- Define initial tasks
- Set task order and dependencies
- Establish completion criteria

### Step 4: Initialize Project Documentation
Create session entry in `SNAPSHOTS/session_bridge.md`:
```
Current Project: [PROJECT_NAME]
Current Task: [TASK_1_NAME]
Last Completed Task: [NONE for new projects]
Next Task: [TASK_2_NAME]
```

### Step 5: Register Project
Add project entry to `LOGS/work_log.md`:
```
## Project: [PROJECT_NAME]
- **Created**: [DATE]
- **Description**: [ONE_LINE_PURPOSE]
- **Status**: Initialized
- **Lead**: [OWNER_NAME]
```

### Step 6: Begin Project Execution
Follow the documented task queue. Read all required documents before starting work:
- Constitution and roles (from AI_OS)
- Project-specific documentation
- Task queue and requirements

## Example Project Structure

```
PROJECTS/MY_NEW_PROJECT/
├── README.md                    # Project overview
├── context.md                   # Scope and requirements
├── architecture.md              # System design
├── task_queue.md               # Work breakdown
├── LOGS/
│   └── project_log.md          # Project-specific logs
├── SNAPSHOTS/
│   └── project_snapshot.md     # Current state snapshot
└── DELIVERABLES/
    ├── docs/                   # Documentation output
    ├── code/                   # Code artifacts
    └── reports/                # Generated reports
```

## Project Naming Convention

Use descriptive, SCREAMING_SNAKE_CASE names:
- ✓ AI_ORG_TEST
- ✓ DATA_PIPELINE_V2
- ✓ API_GATEWAY_INTEGRATION
- ✗ my_project (lowercase)
- ✗ MyProject (camelCase)
- ✗ my-project (kebab-case)

## Quality Checklist

Before declaring a project ready:
- [ ] All core documentation files completed
- [ ] Task queue properly defined
- [ ] Initial snapshot created
- [ ] Project entry in work_log.md
- [ ] Follows TEMPLATES/project_template structure
- [ ] Uses SCREAMING_SNAKE_CASE naming
- [ ] Located in PROJECTS/ directory

## Common Pitfalls

1. **Creating projects outside PROJECTS/** — Always use PROJECTS/ directory
2. **Skipping the template** — Template provides essential structure; do not reinvent
3. **Incomplete documentation** — All files must be present; leave nothing blank
4. **Inconsistent naming** — Use SCREAMING_SNAKE_CASE exclusively for project names
5. **Missing snapshots** — Always create initial snapshot entry for session tracking

## Related Documents

- `TEMPLATES/project_template` — Standard template
- `AI_OS/constitution.md` — System principles
- `AI_OS/roles.md` — Role definitions
- `LOGS/work_log.md` — Global activity log
