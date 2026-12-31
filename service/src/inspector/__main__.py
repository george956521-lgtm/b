"""Entry point for `python -m inspector`."""

from __future__ import annotations

import sys
from pathlib import Path

from .app import summarize_workspace


def main() -> int:
    root = Path.cwd()
    summary = summarize_workspace(root)
    print(f"workspace: {summary.root}")
    print(f"python files: {summary.python_files}")
    print(f"directories: {summary.directories}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
