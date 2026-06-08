#!/usr/bin/env bash
# Publish marketing/devto-post.md to Dev.to via Forem API.
# Requires: DEVTO_API_KEY in environment (Settings → Extensions → DEV API Keys)
set -euo pipefail

ROOT="$(cd "$(dirname "$0")/.." && pwd)"
POST="$ROOT/marketing/devto-post.md"

if [[ -z "${DEVTO_API_KEY:-}" ]]; then
  echo "ERROR: Set DEVTO_API_KEY (https://dev.to/settings/extensions)" >&2
  exit 1
fi

export POST_PATH="$POST"

python3 - <<'PY'
import json
import os
import re
import urllib.request
from pathlib import Path

post_path = Path(os.environ.get("POST_PATH", ""))
text = post_path.read_text(encoding="utf-8")

fm = {}
body = text
m = re.match(r"^---\s*\n(.*?)\n---\s*\n(.*)$", text, re.S)
if m:
    for line in m.group(1).splitlines():
        k, v = line.split(":", 1)
        fm[k.strip()] = v.strip()
    body = m.group(2).strip()

tags = [t.strip() for t in fm.get("tags", "hardware").split(",")]
payload = {
    "article": {
        "title": fm.get("title", "awesome-dvt-automation launch"),
        "body_markdown": body,
        "published": fm.get("published", "true").lower() == "true",
        "canonical_url": fm.get("canonical_url", ""),
        "tags": tags,
    }
}

req = urllib.request.Request(
    "https://dev.to/api/articles",
    data=json.dumps(payload).encode("utf-8"),
    headers={
        "api-key": os.environ["DEVTO_API_KEY"],
        "Content-Type": "application/json",
        "Accept": "application/vnd.forem.api-v1+json",
    },
    method="POST",
)
with urllib.request.urlopen(req, timeout=60) as resp:
    data = json.loads(resp.read().decode())
print("Published:", data.get("url", data))
PY
