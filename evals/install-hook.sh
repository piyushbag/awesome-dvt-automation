#!/usr/bin/env bash
# Install a pre-push hook that runs evals/check.py
set -euo pipefail

ROOT="$(cd "$(dirname "$0")/.." && pwd)"
HOOK="$ROOT/.git/hooks/pre-push"

cat > "$HOOK" <<'EOF'
#!/usr/bin/env bash
set -euo pipefail
ROOT="$(git rev-parse --show-toplevel)"
echo "Running awesome-dvt-automation eval harness..."
python3 "$ROOT/evals/check.py"
python3 "$ROOT/scripts/validate-guardrails.py"
EOF

chmod +x "$HOOK"
echo "Installed pre-push hook at $HOOK"
