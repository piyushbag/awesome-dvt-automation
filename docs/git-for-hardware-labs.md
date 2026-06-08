# Git for Hardware Labs

Version-control validation the same way you version-control firmware: test plans, thresholds, and lab configs in Git; artifacts in CI.

## What to commit

| Commit | Do not commit |
| ------ | ------------- |
| `places.yaml` / labgrid configs (no secrets) | Instrument passwords, API keys |
| pytest tests and OpenTAP TestPlans | Raw multi-GB waveforms |
| Pass/fail thresholds as code | Customer-specific NDA logs |
| `requirements.txt` / lockfiles | `.env` with BMC credentials |
| Doorstop requirements linking to tests | Binary firmware images (use LFS or artifact store) |

## Self-hosted GitHub Actions runner

1. Provision a lab PC on the DUT VLAN with `actions/runner`
2. Label it `hardware-lab` — never run instrument tests on shared cloud runners
3. Gate merges on `pytest -m "not hardware"` in cloud CI; run full hardware suite on the self-hosted label

```yaml
# .github/workflows/hardware-regression.yml
name: Hardware Regression
on:
  workflow_dispatch:
  push:
    branches: [main]

jobs:
  lab-tests:
    runs-on: [self-hosted, hardware-lab]
    steps:
      - uses: actions/checkout@v4
      - uses: actions/setup-python@v5
        with:
          python-version: "3.12"
      - run: pip install -r requirements.txt
      - run: pytest --lg-env places.yaml -v --junitxml=results.xml
      - uses: actions/upload-artifact@v4
        with:
          name: junit-results
          path: results.xml
```

## Regression discipline

- Treat threshold changes like API changes — require PR review
- Attach Allure or JUnit XML to every run
- Diff `pytest-regressions` golden files when firmware changes expected behavior
- Rotate featured tools monthly via this repo's [monthly discovery workflow](../.github/workflows/monthly-update.yml)
