# I mapped every open-source post-silicon validation tool into one repo. Here's what the gaps revealed.

Most "hardware test" lists stop at oscilloscopes. Real validation doesn't.

I published [awesome-dvt-automation](https://github.com/piyushbag/awesome-dvt-automation): a curated map of the entire post-silicon validation pipeline, built around open-source tools, stack integration notes (OpenTAP, labgrid, PyMeasure, pytest), and monthly automated discovery. Building it surfaced something I didn't expect: the knowledge gap isn't whether the tools exist. It's that no one's mapped how they connect in a real DVT lab.

> **What you'll find in this post**
> - Why I built the repo and what gap it fills
> - The 12 stages most validation teams run but rarely document
> - How open-source covers more of the lab than most engineers realize
> - How to use the repo, not just star it

---

## The proprietary test executive problem

Enterprise hardware labs often run on TestStand, LabVIEW sequences, or custom C# station runners tied to vendor instrument drivers. Licenses, seat counts, and opaque glue code make it hard for new engineers to see the full pipeline.

The common response is "just use Python." That's not wrong. labgrid, PyMeasure, and pytest are mature. OpenTAP has a real plugin ecosystem. ocp-diag-core standardizes platform health checks.

But "just use Python" answers maybe four of the twelve stages. What about board farms? SerDes compliance scripts? Power/thermal soak automation? Result triage at scale? That's where fragmentation starts.

That's what this repo is for.

---

## The 12-stage pipeline

**Test Planning → Lab Infrastructure → Instrument Control → Silicon Bring-up → Protocol Validation → SerDes & SI → Power & Energy → Thermal Stress → Test Execution → Results & Triage → Hardware CI/CD → Agentic Automation**

Each stage has dedicated open-source tools. The repo links 81 of them with one-line "why use it" notes and stack integration hints.

> **Insight:** The hardest part isn't learning PyMeasure. It's knowing which tools exist for board-farm orchestration, post-silicon protocol work, and hardware regression, and how to wire them without breaking your existing OpenTAP or pytest setup.

---

## What makes this different from RTL verification lists

[awesome-open-hardware-verification](https://github.com/ben-marshall/awesome-open-hardware-verification) owns pre-silicon (cocotb, formal, UVM-adjacent flows). [awesome-pcb-workflow](https://github.com/piyushbag/awesome-pcb-workflow) owns PCB design through board test.

**awesome-dvt-automation** owns what happens after silicon integrates: the platform hardware DVT lab.

---

## Monthly automation

On the 1st of each month, a GitHub Action searches for new qualifying tools, rotates Featured This Month, and opens a PR. Eval harness + Mergify + Cursor Bugbot gate merges. Watch the repo if you want the stream.

---

## How to use it

1. Star and watch [the repo](https://github.com/piyushbag/awesome-dvt-automation)
2. Find your stage in the workflow map
3. Read the stack integration cheatsheet
4. Open a PR if you maintain a tool we missed

Full companion guide: [piyushbag.com/blog/open-source-post-silicon-validation-stack](https://piyushbag.com/blog/open-source-post-silicon-validation-stack)
