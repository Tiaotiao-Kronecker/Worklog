---
name: worklog-manager
description: Use when a project needs a reusable session worklog, handoff note, experiment traceability record, or active.md/archive snapshot workflow. Helps initialize docs/worklog, inspect status, refresh timestamps, snapshot before major changes, and keep results plus interpretation in a consistent project-local format.
metadata:
  short-description: Manage reusable project worklogs
---

# Worklog Manager

Use this skill when the user asks to create, update, inspect, snapshot, or standardize a project worklog or handoff file.

The default project convention is:

```text
docs/worklog/active.md
docs/worklog/archive/
```

## Quick Workflow

1. Identify the project root. Use the current working directory unless the user names another project path.
2. Initialize if needed:

```bash
python /home/user/.codex/skills/worklog-manager/scripts/worklog.py init --base-dir /path/to/project
```

3. Inspect current state before editing:

```bash
python /home/user/.codex/skills/worklog-manager/scripts/worklog.py status --base-dir /path/to/project
```

4. Snapshot before changing main experiment flow, ablation matrices, dataset contracts, or major plans:

```bash
python /home/user/.codex/skills/worklog-manager/scripts/worklog.py snapshot --base-dir /path/to/project --note "before major change"
```

5. Edit `docs/worklog/active.md` directly using the repository's normal editing workflow.
6. Refresh the timestamp after meaningful updates:

```bash
python /home/user/.codex/skills/worklog-manager/scripts/worklog.py refresh --base-dir /path/to/project
```

## Active Worklog Shape

Keep these sections unless the project has stronger local conventions:

```text
Current Objective
Current Execution Slice
Latest Results
Current Interpretation
Open Decisions Or Blockers
Next Session Entry Point
```

For research or experiment projects, preserve traceability for important results:

```text
config path
config fingerprint when available
run tag / suite name
summary path
report path
artifact path
```

Record both results and interpretation. Do not only paste metrics.

## Writing Guidance

- State the purpose of a run or operation before listing commands or metrics.
- Use concrete artifact paths when results matter.
- Mark unresolved decisions separately from next steps.
- Do not overwrite unrelated user notes.
- If a project has its own `AGENTS.md` or worklog convention, follow that convention over this default.

