#!/usr/bin/env python3
from __future__ import annotations

import argparse
import re
import shutil
from datetime import datetime
from pathlib import Path


def project_root(base_dir: str | Path | None = None) -> Path:
    if base_dir is not None:
        return Path(base_dir).expanduser().resolve()
    return Path.cwd().resolve()


def worklog_paths(base_dir: str | Path | None = None) -> dict[str, Path]:
    root = project_root(base_dir)
    docs_dir = root / "docs"
    worklog_dir = docs_dir / "worklog"
    archive_dir = worklog_dir / "archive"
    active_file = worklog_dir / "active.md"
    readme_file = worklog_dir / "README.md"
    return {
        "root": root,
        "docs": docs_dir,
        "worklog": worklog_dir,
        "archive": archive_dir,
        "active": active_file,
        "readme": readme_file,
    }


def default_active_content(root: Path, now: datetime | None = None) -> str:
    timestamp = now or datetime.now()
    return f"""# Active Worklog

- Last updated: {timestamp.date().isoformat()}
- Repository: `{root}`

## Current Objective
- Describe the current goal.

## Current Execution Slice
- Describe the active implementation, writing, research, or debugging slice.

## Latest Results
- Record the most recent outputs, metrics, decisions, or artifacts.

## Current Interpretation
- Explain what the latest results mean and what they do not prove.

## Open Decisions Or Blockers
- Record blockers, unresolved design choices, or external dependencies.

## Next Session Entry Point
1. Add the immediate next step.
2. Add the second step.
"""


def ensure_structure(base_dir: str | Path | None = None) -> dict[str, Path]:
    paths = worklog_paths(base_dir)
    paths["docs"].mkdir(parents=True, exist_ok=True)
    paths["worklog"].mkdir(parents=True, exist_ok=True)
    paths["archive"].mkdir(parents=True, exist_ok=True)
    if not paths["readme"].exists():
        paths["readme"].write_text(
            "# Worklog\n\n"
            "Use `active.md` for the current handoff state and `archive/` for snapshots.\n",
            encoding="utf-8",
        )
    if not paths["active"].exists():
        paths["active"].write_text(default_active_content(paths["root"]), encoding="utf-8")
    return paths


def _replace_last_updated(text: str, now: datetime) -> str:
    replacement = f"- Last updated: {now.date().isoformat()}"
    if re.search(r"^- Last updated: .*$", text, flags=re.MULTILINE):
        return re.sub(r"^- Last updated: .*$", replacement, text, count=1, flags=re.MULTILINE)
    return replacement + "\n" + text


def status_text(base_dir: str | Path | None = None) -> str:
    paths = ensure_structure(base_dir)
    content = paths["active"].read_text(encoding="utf-8").strip()
    return f"Active worklog: {paths['active']}\n\n{content}\n"


def refresh_active(base_dir: str | Path | None = None, now: datetime | None = None) -> Path:
    paths = ensure_structure(base_dir)
    timestamp = now or datetime.now()
    content = paths["active"].read_text(encoding="utf-8")
    content = _replace_last_updated(content, timestamp)
    paths["active"].write_text(content, encoding="utf-8")
    return paths["active"]


def _clean_note(note: str) -> str:
    cleaned = re.sub(r"[^a-zA-Z0-9_-]+", "-", note.strip()).strip("-").lower()
    return cleaned[:80]


def snapshot_active(note: str | None = None, base_dir: str | Path | None = None) -> Path:
    paths = ensure_structure(base_dir)
    timestamp = datetime.now().strftime("%Y%m%d-%H%M%S")
    suffix = ""
    if note:
        cleaned = _clean_note(note)
        if cleaned:
            suffix = f"-{cleaned}"
    target = paths["archive"] / f"{timestamp}{suffix}.md"
    shutil.copy2(paths["active"], target)
    return target


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description="Project worklog helper")
    parser.add_argument("command", choices=["init", "status", "refresh", "snapshot"])
    parser.add_argument("--note", default=None, help="Optional note for snapshot filenames.")
    parser.add_argument("--base-dir", default=None, help="Project root. Defaults to current directory.")
    return parser


def main() -> None:
    args = build_parser().parse_args()
    if args.command == "init":
        paths = ensure_structure(args.base_dir)
        print(paths["active"])
    elif args.command == "status":
        print(status_text(args.base_dir))
    elif args.command == "refresh":
        print(refresh_active(args.base_dir))
    elif args.command == "snapshot":
        print(snapshot_active(args.note, args.base_dir))


if __name__ == "__main__":
    main()
