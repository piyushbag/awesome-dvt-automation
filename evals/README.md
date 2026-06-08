# awesome-dvt-automation eval harness

Deterministic checks for README quality, employer-IP guardrails, and automation scripts. **No LLM API calls.**

## Quick start

```bash
python3 evals/check.py
python3 scripts/validate-guardrails.py
```

Expected: all checks **PASS** before opening a PR.

## Suites

| Suite | Flag | What it checks |
|-------|------|----------------|
| structure | `--structure` | Required files, README sections, discovery config, featured count |
| guardrails | `--guardrails` | Banned employer terms; CONTRIBUTING exclusion language |
| tools | `--tools` | ≥50 stage tools, 4-column rows, no duplicate URLs |
| scripts | `--scripts` | `monthly_update.py`, `notify_cursor.py`, eval scripts compile |

Criteria: `evals/criteria/inclusion-criteria.json`

## CI

Workflow: `.github/workflows/ci.yml`

| Check name | Job |
|------------|-----|
| Guardrail config | Validates BUGBOT, Mergify, CodeRabbit-off |
| DVT eval harness | Runs this file |
| Validate links and formatting | markdownlint + link check |

## Pre-push hook

```bash
bash evals/install-hook.sh
```

## Review agents

- **Cursor Bugbot** reads `.cursor/BUGBOT.md`
- **Mergify** auto-merges when CI + Bugbot pass — see `.mergify.yml`
