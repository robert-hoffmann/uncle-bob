#!/usr/bin/env python3
"""Scaffold the UB Go golangci-lint starter into a target repository."""

from __future__ import annotations

import argparse
from pathlib import Path

EXISTING_CONFIG_NAMES = (
    ".golangci.yml",
    ".golangci.yaml",
    ".golangci.toml",
    ".golangci.json",
)


def copy_if_missing(source: Path, target: Path) -> str:
    if target.exists():
        return f"skip  {target}"
    target.write_text(source.read_text(encoding="utf-8"), encoding="utf-8")
    return f"write {target}"


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Copy the UB Go golangci-lint starter into a target repository."
    )
    parser.add_argument(
        "target_root",
        help="Target repository root that should receive the golangci-lint starter.",
    )
    args = parser.parse_args()

    script_path = Path(__file__).resolve()
    template_root = script_path.parent.parent / "assets" / "golangci-template"
    target_root = Path(args.target_root).resolve()

    if not target_root.exists() or not target_root.is_dir():
        raise SystemExit(
            f"Target root does not exist or is not a directory: {target_root}"
        )

    existing = [
        target_root / name
        for name in EXISTING_CONFIG_NAMES
        if (target_root / name).exists()
    ]
    if existing:
        for path in existing:
            print(f"skip  {path} (existing golangci-lint config is repo truth)")
        print()
        print("No files written: adapt the existing config instead of scaffolding.")
        return 0

    results = [
        copy_if_missing(
            template_root / ".golangci.yml", target_root / ".golangci.yml"
        )
    ]

    for line in results:
        print(line)

    print()
    print("Next steps:")
    print("1. Review enabled linters and exclusion paths against repo noise tolerance.")
    print("2. Ensure golangci-lint is installed or wired in CI for the target repo.")
    print("3. Run: golangci-lint run ./...")

    return 0


if __name__ == "__main__":
    raise SystemExit(main())
