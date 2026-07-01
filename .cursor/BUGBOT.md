# awesome-dvt-automation — Bugbot review rules

Project: public curated list of **post-silicon validation** open-source tools. CC0-1.0.

## Hard guardrails (blocking)

- **No employer-specific tooling** — do not add employer names, internal pipeline names, or proprietary lab tools without a public OSS release.
- **No weakening evals** — do not lower `min_tool_entries`, remove `banned_terms`, or skip CI checks without explicit maintainer approval in the PR description.
- **Clean-room curation** — entries must be publicly documented OSS tools; no NDA-only or internal-only utilities.

## evals/

Deterministic harness. `python3 evals/check.py` must pass before merge.

- Do not delete or bypass banned-term checks in `evals/criteria/inclusion-criteria.json`.
- If `evals/` changes, PR description must note local run: `python3 evals/check.py`.
- Required CI check name: **DVT eval harness**.

## README.md

Tool additions must follow CONTRIBUTING table format:

```markdown
| [🔧 Tool](url) | One-sentence active-voice description | Stack integration note or — | LICENSE |
```

- Place entries in the correct workflow stage section.
- One canonical URL per tool — no duplicate rows across stages.
- Descriptions must be factual; no marketing fluff or unverified claims.
- Cross-link pre-silicon lists where relevant; do not duplicate entire RTL verification catalogs.

## scripts/ and .github/

- `scripts/monthly_update.py` discovery queries must keep `NOT awesome in:name` filters.
- Monthly automation opens PRs (`monthly-automation` label) — never bypass evals for auto-discovered tool rows.
- Do not add `pull_request` path filters on `.github/workflows/ci.yml` (breaks Mergify merge conditions).
- Required CI checks: `Guardrail config`, `DVT eval harness`, `Validate links and formatting`.

## .mergify.yml

Merge queue requires:

- `@github-actions/DVT eval harness`
- `@github-actions/Guardrail config`
- `@cursor/Cursor Bugbot` (success or neutral = review finished)

## CONTRIBUTING.md

Reject PRs that list employer-specific or internal-only tools. Flag self-promotion without documentation or community adoption.
