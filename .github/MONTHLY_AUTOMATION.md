# Monthly tool discovery automation

On the **1st of each month at 09:00 UTC**, GitHub Actions discovers new post-silicon validation tools, rotates **Featured This Month**, and opens a PR for review/merge.

## How it works

```text
cron (1st @ 09:00 UTC) or manual dispatch
        ↓
scripts/monthly_update.py  ← GitHub Search API + discovery-config.json
        ↓
evals/check.py + markdownlint
        ↓
PR branch automated/monthly-YYYY-MM  →  Mergify auto-merge when CI + Bugbot pass
        ↓
scripts/notify_cursor.py  →  Cursor Automation webhook (optional)
```

Unlike [awesome-pcb-workflow](https://github.com/piyushbag/awesome-pcb-workflow) (direct push to `main`), this repo uses **PR delivery** because branch protection requires all changes through pull requests.

## Manual run

GitHub → **Actions** → **Monthly Tool Discovery & Featured Update** → **Run workflow**

| Input | Effect |
|-------|--------|
| `dry_run: true` | Preview discovery in logs only — no PR |
| `dry_run: false` | Full run — opens or updates monthly PR |

Local dry-run (needs `GITHUB_TOKEN`):

```bash
export GITHUB_TOKEN=$(gh auth token)
python scripts/monthly_update.py --dry-run
```

## Discovery config

`.github/discovery-config.json` controls:

| Setting | Default | Purpose |
|---------|---------|---------|
| `min_stars` | 25 | Minimum GitHub stars |
| `max_new_tools_per_month` | 5 | Cap on new README rows per run |
| `cooldown_months` | 6 | Featured tool rotation cooldown |
| `searches` | 11 queries | Stage-specific GitHub search queries |

Banned employer terms are loaded from `evals/criteria/inclusion-criteria.json` and filtered during discovery.

## GitHub secrets (optional)

| Secret | Required | Purpose |
|--------|----------|---------|
| `GITHUB_TOKEN` | Built-in | GitHub Search API + PR creation |
| `WORKFLOW_PUSH_TOKEN` | Optional | PAT with `contents` + `pull-requests` if default token is insufficient |
| `CURSOR_AUTOMATION_WEBHOOK_URL` | Optional | Cursor Automation webhook for human-readable notifications |
| `CURSOR_AUTOMATION_WEBHOOK_KEY` | Optional | Bearer token for webhook auth |

## Cursor Automation notification

1. Cursor → **Automations** → **New automation**
2. Trigger: **Webhook**
3. Import prompt from `.github/cursor-automation-prefill.json` or `.cursor/automations/dvt-monthly-update.json`
4. Paste webhook URL + key into repo secrets
5. Monthly workflow posts JSON summary after each run

Notification includes: `month_label`, `featured_tools`, `added_tools`, `pr_url`, `workflow_run_url`.

## Observability pass/fail

| Pass | Fail |
|------|------|
| PR opened with label `monthly-automation` | Workflow failed before PR step |
| Eval harness green on PR | Eval fails after bad discovery row |
| Mergify merges to `main` | PR stuck — check CI / Bugbot / Mergify app |
| Cursor notification received (if configured) | Webhook secret missing — workflow still succeeds |
