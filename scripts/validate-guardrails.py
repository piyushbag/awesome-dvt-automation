#!/usr/bin/env python3
"""Validate Cursor Bugbot, Mergify, and GitHub Actions guardrail configs."""

from __future__ import annotations

import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent

REQUIRED_FILES = [
    ROOT / ".coderabbit.yaml",
    ROOT / ".cursor/BUGBOT.md",
    ROOT / ".mergify.yml",
    ROOT / ".github/workflows/ci.yml",
    ROOT / "evals/check.py",
    ROOT / "evals/criteria/inclusion-criteria.json",
]


def read_text(path: Path) -> str:
    return path.read_text(encoding="utf-8")


def validate_coderabbit_disabled() -> list[str]:
    violations: list[str] = []
    text = read_text(ROOT / ".coderabbit.yaml")

    if "auto_review:" not in text or "enabled: false" not in text:
        violations.append(".coderabbit.yaml: reviews.auto_review.enabled must be false")

    if "opt_out: true" not in text:
        violations.append(".coderabbit.yaml: knowledge_base.opt_out must be true")

    return violations


def validate_bugbot() -> list[str]:
    violations: list[str] = []
    text = read_text(ROOT / ".cursor/BUGBOT.md")

    for needle in ("evals/", "README.md", "employer-specific", "DVT eval harness"):
        if needle not in text:
            violations.append(f".cursor/BUGBOT.md: missing review rule reference to {needle}")

    if "arista" not in text.lower():
        violations.append(".cursor/BUGBOT.md: must document banned employer-term guardrail")

    return violations


def validate_mergify() -> list[str]:
    violations: list[str] = []
    text = read_text(ROOT / ".mergify.yml")

    checks = (
        "merge_protections:",
        "DVT eval harness",
        "Guardrail config",
        "auto_merge_conditions:",
        "queue_rules:",
        "Cursor Bugbot",
        "check-success-or-neutral",
    )
    for needle in checks:
        if needle not in text:
            violations.append(f".mergify.yml: missing {needle}")

    if "coderabbit" in text.lower():
        violations.append(".mergify.yml: must not reference CodeRabbit")

    return violations


def validate_inclusion_criteria() -> list[str]:
    violations: list[str] = []
    path = ROOT / "evals/criteria/inclusion-criteria.json"
    data = json.loads(path.read_text(encoding="utf-8"))
    if data.get("repo") != "awesome-dvt-automation":
        violations.append("inclusion-criteria.json: repo must be awesome-dvt-automation")
    if not data.get("banned_terms"):
        violations.append("inclusion-criteria.json: banned_terms must be non-empty")
    return violations


def main() -> int:
    errors: list[str] = []

    for path in REQUIRED_FILES:
        if not path.exists():
            errors.append(f"missing required file: {path.relative_to(ROOT)}")

    if errors:
        for err in errors:
            print(f"FAIL: {err}", file=sys.stderr)
        return 1

    try:
        errors.extend(validate_coderabbit_disabled())
        errors.extend(validate_bugbot())
        errors.extend(validate_mergify())
        errors.extend(validate_inclusion_criteria())
    except (json.JSONDecodeError, OSError) as exc:
        errors.append(str(exc))

    if errors:
        for err in errors:
            print(f"FAIL: {err}", file=sys.stderr)
        return 1

    print("PASS: guardrail configs valid (CodeRabbit off, BUGBOT.md, Mergify, CI, inclusion criteria)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
