"""Verification helpers for the public showcase repository."""

from __future__ import annotations

import re
import sys
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
FORBIDDEN_PATHS = [
    ROOT / "apps" / "web" / "src",
    ROOT / "apps" / "fastapi" / "services",
    ROOT / "apps" / "fastapi" / "db" / "migrations",
    ROOT / "docs" / "redesign",
    ROOT / "docs" / "roadmap",
    ROOT / "docs" / "agent",
    ROOT / "docs" / "private",
    ROOT / "legacy",
]
SECRET_PATTERNS = [
    re.compile(r"postgresql\+psycopg://", re.IGNORECASE),
    re.compile(r"api[_-]?key", re.IGNORECASE),
    re.compile(r"\bpassword\b", re.IGNORECASE),
    re.compile(r"\btoken\b", re.IGNORECASE),
    re.compile(r"@[A-Za-z0-9_.-]+\.[A-Za-z]{2,}"),
]
IGNORE_FILES = {
    ".taskmaster/tasks/tasks.json",
    ".taskmaster/docs/public-showcase-prd.md",
}


def iter_text_files() -> list[Path]:
    return [
        path for path in ROOT.rglob("*")
        if path.is_file() and path.relative_to(ROOT).as_posix() not in IGNORE_FILES
    ]


def main() -> int:
    failures: list[str] = []

    for path in FORBIDDEN_PATHS:
        if path.exists():
            failures.append(f"Forbidden path exists: {path.relative_to(ROOT).as_posix()}")

    for path in iter_text_files():
        if path.suffix.lower() not in {".md", ".py", ".json", ".txt", ".csv"}:
            continue
        text = path.read_text(encoding="utf-8")
        for pattern in SECRET_PATTERNS:
            if pattern.search(text):
                if path.relative_to(ROOT).as_posix() == "README.md" and pattern.pattern == r"\btoken\b":
                    continue
                failures.append(
                    f"Suspicious pattern {pattern.pattern!r} found in {path.relative_to(ROOT).as_posix()}"
                )

    if failures:
        print("VERIFICATION FAIL")
        for failure in failures:
            print(failure)
        return 1

    print("VERIFICATION PASS")
    return 0


if __name__ == "__main__":
    sys.exit(main())
