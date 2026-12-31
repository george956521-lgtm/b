"""Small standard-library helpers used by the demo service."""

from __future__ import annotations

from dataclasses import dataclass
from pathlib import Path


@dataclass(frozen=True)
class WorkspaceSummary:
    root: str
    python_files: int
    directories: int

    def as_dict(self) -> dict[str, object]:
        return {
            "root": self.root,
            "python_files": self.python_files,
            "directories": self.directories,
        }


def summarize_workspace(root: str | Path) -> WorkspaceSummary:
    """Return a compact summary of a directory tree."""

    base = Path(root).resolve()
    python_files = 0
    directories = 0

    for entry in base.rglob("*"):
        if entry.is_dir():
            directories += 1
        elif entry.suffix == ".py":
            python_files += 1

    return WorkspaceSummary(root=str(base), python_files=python_files, directories=directories)
