# awesome-dvt-automation guardrails

CI/CD, **Cursor Bugbot**, and **Mergify** enforce README quality and employer-IP guardrails before anything merges to `main`.

## Pipeline overview

```mermaid
flowchart LR
    PR[Pull request] --> CI[GitHub Actions CI]
    CI --> GC[Guardrail config]
    CI --> EH[DVT eval harness]
    CI --> VM[Validate links and formatting]
    PR --> BB[Cursor Bugbot review]
    GC --> MP[Mergify Merge Protections]
    EH --> MP
    VM --> MP
    BB --> MP
    MP --> MQ[Mergify merge queue]
    MQ --> MAIN[main branch]
```

## Required GitHub Apps

Install on **piyushbag/awesome-dvt-automation**:

| App | Purpose | Install |
|-----|---------|---------|
| **Mergify** | Merge protections, merge queue, auto-merge | [github.com/apps/mergify](https://github.com/apps/mergify) |
| **Cursor** (Bugbot) | AI PR review via `Cursor Bugbot` check | [Cursor dashboard → Bugbot](https://cursor.com/dashboard?tab=bugbot) |

Enable Bugbot on this repo in the Cursor dashboard. Open one test PR to register the `Cursor Bugbot` check in branch protection.

**CodeRabbit** (if org-wide): disable for this repo at [app.coderabbit.ai](https://app.coderabbit.ai) → Repositories. Backup: `.coderabbit.yaml` sets `auto_review.enabled: false`.

## Branch protection (recommended)

After first PR registers checks, require on `main`:

| Check | Job |
|-------|-----|
| Guardrail config | `guardrail-config` |
| DVT eval harness | `eval-harness` |
| Validate links and formatting | `validate-markdown` |
| Mergify Merge Protections | Mergify app |
| Cursor Bugbot | Cursor app (optional block; Mergify accepts success or neutral) |

Template ruleset: `.github/rulesets/main-protection.json`

```bash
gh api repos/piyushbag/awesome-dvt-automation/rulesets --input .github/rulesets/main-protection.json
```

## Local workflow

```bash
python3 evals/check.py
python3 scripts/validate-guardrails.py
```

Optional pre-push hook:

```bash
bash evals/install-hook.sh
```

## What evals enforce

| Suite | Checks |
|-------|--------|
| **structure** | Required files, README sections, discovery config, featured count |
| **guardrails** | Banned employer terms absent; CONTRIBUTING exclusion present |
| **tools** | ≥50 stage tools, 4-column rows, no duplicate URLs |
| **scripts** | Python automation scripts compile |

Criteria source: `evals/criteria/inclusion-criteria.json`

## Code reviewer agents

| Agent | Config | Role |
|-------|--------|------|
| **Cursor Bugbot** | `.cursor/BUGBOT.md` | PR review — table format, no employer IP, eval hygiene |
| **Mergify** | `.mergify.yml` | Auto-queue and squash-merge when CI + Bugbot pass |
| **Monthly notifier** | `.github/cursor-automation-prefill.json` | Webhook summary after monthly tool discovery |
