# Worklog Manager Skill

Reusable Codex skill for project worklogs and handoff files.

## Install

Clone this repository as a Codex skill:

```bash
mkdir -p ~/.codex/skills
git clone <repo-url> ~/.codex/skills/worklog-manager
```

Start a new Codex session after installing so the skill metadata is loaded.

## Manual CLI

The bundled helper can also be used directly:

```bash
python ~/.codex/skills/worklog-manager/scripts/worklog.py init --base-dir /path/to/project
python ~/.codex/skills/worklog-manager/scripts/worklog.py status --base-dir /path/to/project
python ~/.codex/skills/worklog-manager/scripts/worklog.py refresh --base-dir /path/to/project
python ~/.codex/skills/worklog-manager/scripts/worklog.py snapshot --base-dir /path/to/project --note "before-change"
```

It creates and maintains:

```text
docs/worklog/active.md
docs/worklog/archive/
```

## Skill Contents

- `SKILL.md`: Codex workflow instructions.
- `scripts/worklog.py`: deterministic helper for `init`, `status`, `refresh`, and `snapshot`.

