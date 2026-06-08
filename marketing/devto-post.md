---
title: The Open-Source Post-Silicon Validation Stack (81 Tools, 12 Stages)
published: true
tags: hardware, opensource, testing, automation
canonical_url: https://piyushbag.com/blog/open-source-post-silicon-validation-stack
---

Most "hardware test" lists stop at oscilloscopes. Real post-silicon validation is a **12-stage pipeline**: planning, lab infra, instruments, bring-up, protocols, SerDes, power, thermal, execution, triage, CI/CD, and agents.

I built **[awesome-dvt-automation](https://github.com/piyushbag/awesome-dvt-automation)** to map **81 open-source tools** across that pipeline, with stack integration notes for OpenTAP, labgrid, PyMeasure, and pytest.

## Why this list exists

- [awesome-open-hardware-verification](https://github.com/ben-marshall/awesome-open-hardware-verification) → pre-silicon RTL/HDL
- [awesome-pcb-workflow](https://github.com/piyushbag/awesome-pcb-workflow) → PCB design through board test
- **awesome-dvt-automation** → post-silicon platform DVT labs

## Featured tools

| Tool | Role |
|------|------|
| labgrid | Board farm control + pytest |
| OpenTAP | Test sequencer plugins |
| PyMeasure | SCPI instrument drivers |
| ocp-diag-core | OCP platform diagnostics |
| pytest | Lab CI glue |

## Integration cheatsheet

```text
OpenTAP  →  PyMeasure / SCPI
pytest   →  labgrid fixtures
ocp-diag →  Grafana / OpenSearch
Actions  →  self-hosted lab runner
```

## Monthly updates

Automated discovery runs on the **1st of each month** (GitHub Action → PR → Mergify). Watch the repo for new tools.

**Star + PR:** https://github.com/piyushbag/awesome-dvt-automation

Long-form guide: https://piyushbag.com/blog/open-source-post-silicon-validation-stack
