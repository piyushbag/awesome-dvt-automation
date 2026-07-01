#!/usr/bin/env python3
"""Deterministic eval harness for awesome-dvt-automation.

Validates README structure, inclusion guardrails, tool table format, and scripts.
No LLM API calls.

Usage:
  python3 evals/check.py
  python3 evals/check.py --structure
  python3 evals/check.py --guardrails
  python3 evals/check.py --tools
"""

from __future__ import annotations

import argparse
import json
import py_compile
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
README = ROOT / "README.md"
CRITERIA = ROOT / "evals/criteria/inclusion-criteria.json"

TABLE_ROW = re.compile(
    r"^\|\s*\[(?P<label>[^\]]+)\]\((?P<url>[^)]+)\)\s*\|\s*(?P<desc>[^|]+)\|"
)
STAGE_HEADING = re.compile(r"^### .+")
GITHUB_REPO = re.compile(r"https?://github\.com/[^/\s)]+/[^/\s)]+")


def load_criteria() -> dict:
    return json.loads(CRITERIA.read_text(encoding="utf-8"))


def record(results: list[tuple[str, bool, str]], name: str, ok: bool, detail: str = "") -> None:
    results.append((name, ok, detail))
    mark = "PASS" if ok else "FAIL"
    suffix = f" — {detail}" if detail else ""
    print(f"{mark}: {name}{suffix}")


def check_required_files(results: list[tuple[str, bool, str]]) -> None:
    required = [
        "README.md",
        "CONTRIBUTING.md",
        "LICENSE",
        "requirements.txt",
        ".mergify.yml",
        ".cursor/BUGBOT.md",
        ".github/workflows/ci.yml",
        "scripts/monthly_update.py",
        ".github/discovery-config.json",
    ]
    for rel in required:
        record(results, f"file exists: {rel}", (ROOT / rel).is_file())


def check_readme_sections(results: list[tuple[str, bool, str]], criteria: dict) -> None:
    text = README.read_text(encoding="utf-8")
    for section in criteria["required_readme_sections"]:
        record(results, f"README section: {section}", section in text)


def check_banned_terms(results: list[tuple[str, bool, str]], criteria: dict) -> None:
    text = README.read_text(encoding="utf-8").lower()
    contributing = (ROOT / "CONTRIBUTING.md").read_text(encoding="utf-8").lower()
    combined = text + "\n" + contributing
    for term in criteria["banned_terms"]:
        found = term.lower() in combined
        record(results, f"banned term absent: {term}", not found, "found in README or CONTRIBUTING" if found else "")


def check_contributing_exclusions(results: list[tuple[str, bool, str]]) -> None:
    text = (ROOT / "CONTRIBUTING.md").read_text(encoding="utf-8").lower()
    record(results, "CONTRIBUTING excludes employer-specific tooling", "employer-specific" in text)


def parse_stage_tool_rows(content: str) -> list[re.Match[str]]:
    start = content.find("## 📂 Tools by Stage")
    end = content.find("### 🎓 Learning Resources", start)
    if start == -1:
        return []
    block = content[start:end] if end != -1 else content[start:]
    rows: list[re.Match[str]] = []
    for line in block.splitlines():
        match = TABLE_ROW.match(line)
        if match:
            rows.append(match)
    return rows


def check_tool_tables(results: list[tuple[str, bool, str]], criteria: dict) -> None:
    content = README.read_text(encoding="utf-8")
    rows = parse_stage_tool_rows(content)
    min_tools = criteria["min_tool_entries"]
    record(results, f"minimum tool entries (>={min_tools})", len(rows) >= min_tools, f"found {len(rows)}")

    bad_rows = 0
    start = content.find("## 📂 Tools by Stage")
    end = content.find("### 🎓 Learning Resources", start)
    block = content[start:end] if start != -1 and end != -1 else ""
    row_lines = [line for line in block.splitlines() if TABLE_ROW.match(line)]
    for line in row_lines:
        parts = [p.strip() for p in line.strip().split("|")]
        # empty + 4 columns (+ optional trailing empty)
        if len(parts) < 5 or len(parts) > 6:
            bad_rows += 1
            continue
        desc = parts[2]
        if len(desc) < 20:
            bad_rows += 1
    record(results, "tool rows have 4 columns and descriptions", bad_rows == 0, f"{bad_rows} malformed rows")

    urls = [m.group("url").strip() for m in rows]
    dupes = len(urls) - len(set(urls))
    record(results, "no duplicate tool URLs in stage tables", dupes == 0, f"{dupes} duplicates")


def check_featured_section(results: list[tuple[str, bool, str]], criteria: dict) -> None:
    content = README.read_text(encoding="utf-8")
    start = content.find("## 🔥 Featured This Month")
    end = content.find("## 🗺 Workflow Map", start)
    block = content[start:end] if start != -1 and end != -1 else ""
    featured_rows = [line for line in block.splitlines() if line.startswith("| ") and "Tool" not in line and "---" not in line]
    expected = criteria["featured_tool_count"]
    record(results, f"featured section has {expected} tools", len(featured_rows) == expected, f"found {len(featured_rows)}")


def check_discovery_config(results: list[tuple[str, bool, str]]) -> None:
    path = ROOT / ".github/discovery-config.json"
    try:
        data = json.loads(path.read_text(encoding="utf-8"))
        ok = bool(data.get("searches")) and bool(data.get("featured_stage_groups"))
        record(results, "discovery-config.json structure", ok)
        searches = data.get("searches", [])
        record(results, "discovery-config has >=10 search queries", len(searches) >= 10, f"found {len(searches)}")
    except json.JSONDecodeError as exc:
        record(results, "discovery-config.json structure", False, str(exc))


def check_monthly_automation(results: list[tuple[str, bool, str]]) -> None:
    workflow = ROOT / ".github/workflows/monthly-update.yml"
    text = workflow.read_text(encoding="utf-8") if workflow.exists() else ""
    record(results, "monthly workflow exists", workflow.is_file())
    record(results, "monthly workflow uses PR delivery", "gh pr create" in text)
    record(results, "monthly workflow runs eval harness", "evals/check.py" in text)
    doc = ROOT / ".github/MONTHLY_AUTOMATION.md"
    record(results, "monthly automation docs exist", doc.is_file())


def check_scripts_compile(results: list[tuple[str, bool, str]]) -> None:
    for rel in ("scripts/monthly_update.py", "scripts/notify_cursor.py", "evals/check.py", "scripts/validate-guardrails.py"):
        path = ROOT / rel
        try:
            py_compile.compile(str(path), doraise=True)
            record(results, f"script compiles: {rel}", True)
        except py_compile.PyCompileError as exc:
            record(results, f"script compiles: {rel}", False, str(exc))


def run_suite(selected: set[str] | None = None) -> int:
    criteria = load_criteria()
    results: list[tuple[str, bool, str]] = []

    suites = {
        "structure": lambda: (
            check_required_files(results),
            check_readme_sections(results, criteria),
            check_discovery_config(results),
            check_featured_section(results, criteria),
            check_monthly_automation(results),
        ),
        "guardrails": lambda: (
            check_banned_terms(results, criteria),
            check_contributing_exclusions(results),
        ),
        "tools": lambda: (check_tool_tables(results, criteria),),
        "scripts": lambda: (check_scripts_compile(results),),
    }

    for name, fn in suites.items():
        if selected and name not in selected:
            continue
        fn()

    passed = sum(1 for _, ok, _ in results if ok)
    total = len(results)
    print(f"\n{passed}/{total} passed")
    return 0 if passed == total else 1


def main() -> None:
    parser = argparse.ArgumentParser(description="awesome-dvt-automation eval harness")
    parser.add_argument("--structure", action="store_true")
    parser.add_argument("--guardrails", action="store_true")
    parser.add_argument("--tools", action="store_true")
    parser.add_argument("--scripts", action="store_true")
    args = parser.parse_args()

    flags = {k for k, v in vars(args).items() if v}
    selected = flags if flags else None
    raise SystemExit(run_suite(selected))


if __name__ == "__main__":
    main()
