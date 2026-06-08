# awesome-dvt-automation launch pack

Repo: https://github.com/piyushbag/awesome-dvt-automation  
Blog (canonical long-form): https://piyushbag.com/blog/open-source-post-silicon-validation-stack

---

## X / Twitter (thread)

**Tweet 1**
```
I mapped the open-source post-silicon validation stack into one repo.

Not pre-silicon UVM. Not PCB EDA.
The lab pipeline: bring-up → instruments → protocols → power → triage → regression.

awesome-dvt-automation 🧵
https://github.com/piyushbag/awesome-dvt-automation
```

**Tweet 2**
```
The gap: tools exist (labgrid, OpenTAP, PyMeasure, pytest fixtures)
but no one shows how they connect in a real DVT lab.

This repo is the workflow map + stack integration cheatsheet.
81 tools. 12 stages. CC0.
```

**Tweet 3**
```
Featured tools:
• labgrid — board farm + pytest
• OpenTAP — test sequencer
• PyMeasure — SCPI instruments
• ocp-diag-core — platform diagnostics
• pytest — lab CI glue

PRs welcome if you maintain something in this space.
```

**Tweet 4**
```
Longer write-up (pipeline + why it matters):
https://piyushbag.com/blog/open-source-post-silicon-validation-stack

Star + watch for monthly tool discovery (automated PRs each month).
```

---

## Reddit — r/embedded

**Title:** `I curated an open-source map of post-silicon validation / DVT automation tools`

**Body:**
```
Most awesome lists cover pre-silicon verification (cocotb, formal) or generic pytest scripts. I wanted a single map for the post-silicon lab pipeline: board farms, instrument control, protocol tests, power/thermal, result triage, and hardware CI.

Repo: https://github.com/piyushbag/awesome-dvt-automation

Stages covered:
- Lab infrastructure (labgrid, remote board access)
- SCPI/LXI instrument control (PyMeasure, PyVISA)
- Bring-up (JTAG, serial, BMC)
- Protocol validation (PCIe, Ethernet, I2C)
- Test execution (OpenTAP, pytest patterns)
- Results & regression

CC0 license. PRs welcome. If I missed your project, open an issue with the tool name + pipeline stage.

(Disclosure: built on personal time — public OSS curation only, no employer tooling inside.)

Companion post: https://piyushbag.com/blog/open-source-post-silicon-validation-stack
```

---

## Reddit — r/ECE (optional second post, 48h later)

**Title:** `Open-source toolchain map for hardware validation labs (post-silicon DVT)`

**Body:** Same as r/embedded, shorten to 3 paragraphs.

---

## Hacker News — Show HN

**Title:** `Show HN: Awesome DVT Automation – open-source post-silicon validation toolchain map`

**URL:** https://github.com/piyushbag/awesome-dvt-automation

**Text (if needed):**
```
Hi HN — curated list of open-source tools for post-silicon design validation: lab automation, instrument control, protocol/power/thermal testing, triage, and hardware regression.

Similar spirit to awesome lists for PCB/RTL, but focused on what happens after silicon comes back.

Would love pointers to tools I missed, especially SerDes compliance, OCP diagnostics, and pytest+labgrid patterns.

Blog: https://piyushbag.com/blog/open-source-post-silicon-validation-stack
```

---

## Dev.to

**Title:** `The Open-Source Post-Silicon Validation Stack (81 Tools, 12 Stages)`

**Tags:** `hardware`, `opensource`, `testing`, `automation`

**Body:** Use shortened version of blog post MDX (see publish script).

**Canonical URL:** https://piyushbag.com/blog/open-source-post-silicon-validation-stack

---

## Substack (paste into editor)

Use `marketing/substack-awesome-dvt-automation.md` (companion to PCB Substack format).

---

## Medium (import story)

Import from: https://piyushbag.com/blog/open-source-post-silicon-validation-stack  
Or paste Substack markdown.

---

## Slack (self-DM or team channel)

```
📡 *awesome-dvt-automation* is live on GitHub.

Curated map of 81 open-source post-silicon validation tools across 12 pipeline stages (labgrid, OpenTAP, PyMeasure, ocp-diag-core, pytest, …).

• Repo: https://github.com/piyushbag/awesome-dvt-automation
• Blog: https://piyushbag.com/blog/open-source-post-silicon-validation-stack
• Monthly discovery: automated PR on the 1st of each month
```

---

## NOT posting (per request)

- LinkedIn
