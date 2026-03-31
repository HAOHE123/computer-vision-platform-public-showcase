"""Generate a public-safe audit inventory for the private repository."""

from __future__ import annotations

import csv
from pathlib import Path


PRIVATE_ROOT = Path(r"C:\Projects\Computer Vision")
PUBLIC_ROOT = Path(__file__).resolve().parents[1]
OUTPUT = PUBLIC_ROOT / "manifests" / "private-audit-inventory.csv"


def should_skip_relative_path(relative: str) -> bool:
    skip_markers = [
        "/node_modules/",
        "/.venv/",
        "/__pycache__/",
        "/.git/"
    ]
    normalized = f"/{relative.replace('\\', '/')}"
    return any(marker in normalized for marker in skip_markers)


def classify(path: Path) -> tuple[str, str, str]:
    relative = path.relative_to(PRIVATE_ROOT).as_posix()

    drop_prefixes = [
        "apps/web/",
        "apps/fastapi/services/",
        "apps/fastapi/db/",
        "docs/redesign/",
        "docs/roadmap/",
        "docs/agent/",
        "docs/private/",
        "legacy/",
        "models/"
    ]
    abstract_prefixes = [
        "apps/fastapi/",
        "core/",
        "platform/",
        "docs/maps/",
        "docs/designs/"
    ]
    carry_exact = {
        "LICENSE",
    }

    if relative in carry_exact:
        return ("CARRY", "candidate public-safe artifact", "")

    if relative.endswith(".env") or "/.env" in relative or relative.startswith(".venv/"):
        return ("DROP", "environment or local runtime material", "")

    if relative in {"AGENTS.md", "AGENT_GUIDE.md", "WORK_SUMMARY.md"}:
        return ("DROP", "internal workflow or internal summary", "")

    if relative.startswith("docs/") and relative.endswith(".md") and "frontend-reference/README.md" in relative:
        return ("ABSTRACT", "convert to higher-level public-safe design reference note", "docs/CAPABILITY_MAP.md")

    if any(relative.startswith(prefix) for prefix in drop_prefixes):
        return ("DROP", "private implementation or internal documentation surface", "")

    if any(relative.startswith(prefix) for prefix in abstract_prefixes):
        return ("ABSTRACT", "rewrite as capability-first public-safe surface", "")

    if relative in {".gitignore", "README.md", "requirements.txt", "requirements-gpu-cu121.txt"}:
        return ("ABSTRACT", "rewrite or omit private runtime specifics", "README.md")

    return ("DROP", "default deny for public release", "")


def main() -> None:
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    rows: list[tuple[str, str, str, str]] = []
    file_paths: list[Path] = []
    for path in PRIVATE_ROOT.rglob("*"):
        try:
            if not path.is_file():
                continue
            if should_skip_relative_path(path.relative_to(PRIVATE_ROOT).as_posix()):
                continue
        except OSError:
            continue
        file_paths.append(path)

    for file_path in sorted(file_paths):
        classification, reason, target = classify(file_path)
        rows.append((file_path.relative_to(PRIVATE_ROOT).as_posix(), classification, reason, target))

    with OUTPUT.open("w", encoding="utf-8", newline="") as handle:
        writer = csv.writer(handle)
        writer.writerow(["private_path", "classification", "reason", "public_target"])
        writer.writerows(rows)


if __name__ == "__main__":
    main()
