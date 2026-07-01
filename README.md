# Awesome DVT Automation [![Awesome](https://awesome.re/badge-flat2.svg)](https://awesome.re)

<div align="center">

<img src="https://raw.githubusercontent.com/andreasbm/readme/master/assets/lines/rainbow.png" alt="banner" width="100%">

<em>Open-source tools for the complete post-silicon validation pipeline.</em><br>
<strong>Lab Automation · Instrument Control · Silicon Bring-up · Protocol Validation · SerDes · Power & Thermal · Test Sequencing · Triage · Hardware CI/CD · Agentic Workflows</strong>

[![GitHub Stars](https://badgen.net/github/stars/piyushbag/awesome-dvt-automation?label=stars&icon=github&color=gold)](https://github.com/piyushbag/awesome-dvt-automation/stargazers)
[![GitHub Forks](https://badgen.net/github/forks/piyushbag/awesome-dvt-automation?label=forks&icon=github)](https://github.com/piyushbag/awesome-dvt-automation/forks)
[![PRs Welcome](https://img.shields.io/badge/PRs-welcome-brightgreen.svg?style=flat-square)](CONTRIBUTING.md)
[![License: CC0-1.0](https://img.shields.io/badge/License-CC0--1.0-lightgrey.svg?style=flat-square)](LICENSE)
[![Works with OpenTAP](https://img.shields.io/badge/Works%20with-OpenTAP-blue?style=flat-square)](https://opentap.io)
[![Works with pytest](https://img.shields.io/badge/Works%20with-pytest-green?style=flat-square)](https://pytest.org)

<img src="https://raw.githubusercontent.com/andreasbm/readme/master/assets/lines/rainbow.png" alt="banner" width="100%">

</div>

## Contents

- [💡 Why This Exists](#-why-this-exists)
- [🚀 Quick Start](#-quick-start)
- [🔥 Featured This Month](#-featured-this-month)
- [🗺 Workflow Map](#-workflow-map)
- [📂 Tools by Stage](#-tools-by-stage)
  - [📋 Test Planning & Coverage](#-test-planning--coverage)
  - [🏭 Lab Infrastructure & Board Farms](#-lab-infrastructure--board-farms)
  - [🔌 Instrument Control & Measurement](#-instrument-control--measurement)
  - [🚀 Silicon Bring-up & Boot](#-silicon-bring-up--boot)
  - [📡 Protocol & Interface Validation](#-protocol--interface-validation)
  - [📶 SerDes & High-Speed Signal Integrity](#-serdes--high-speed-signal-integrity)
  - [⚡ Power & Energy Validation](#-power--energy-validation)
  - [🌡️ Thermal & Environmental Stress](#️-thermal--environmental-stress)
  - [▶️ Test Execution & Sequencing](#️-test-execution--sequencing)
  - [📊 Results, Triage & Dashboards](#-results-triage--dashboards)
  - [🔄 CI/CD & Hardware Regression](#-cicd--hardware-regression)
  - [🔍 Platform Diagnostics & Fleet Ops](#-platform-diagnostics--fleet-ops)
  - [🤖 AI & Agentic Lab Automation](#-ai--agentic-lab-automation)
  - [🎓 Learning Resources](#-learning-resources)
- [🔌 Stack Integration Cheatsheet](#-stack-integration-cheatsheet)
- [⭐ Star History](#-star-history)

---

## 💡 Why This Exists

Most "hardware test" lists stop at oscilloscopes and logic analyzers. Real post-silicon validation is a **12-stage pipeline**, and broken toolchains in any stage kill bring-up velocity. This repo covers **everything** — from test planning to fleet regression — with open-source tools that plug into your existing lab stack or replace proprietary stages entirely.

**Practitioner guides (Piyush Bag):**

- [The open-source post-silicon validation stack](https://www.piyushbag.com/blog/open-source-post-silicon-validation-stack) — stage-by-stage companion to this list
- [Why hardware test teams need MCP before another agent dashboard](https://www.piyushbag.com/blog/why-hardware-test-teams-need-mcp-before-agent-dashboards) — agentic AI and design verification test automation with MCP tool contracts
- [Agentic AI for hardware engineering operations](https://www.piyushbag.com/blog/agentic-ai-hardware-engineering-operations) — closed-loop DVT and factory ops, not another dashboard
- [Full blog: agentic AI, design verification & test automation](https://www.piyushbag.com/blog)

- 🏭 **Full pipeline coverage** — planning, lab infra, instruments, bring-up, protocols, SerDes, power, thermal, execution, triage, CI/CD, and agents.
- 🔧 **Stack-first integration notes** — every tool documents how it connects to OpenTAP, labgrid, PyMeasure, pytest, and SCPI/LXI instruments.
- 🤖 **Agent-ready** — modern scripting and AI patterns for log triage, report parsing, and lab orchestration.
- 📦 **Curated, not dumped** — each entry is verified, actively maintained, with a one-line "why use it" note.
- 🆓 **100% open source** — no vendor lock-in, no paywalls, no telemetry.

> **Scope:** Post-silicon and platform hardware DVT. Pre-silicon RTL verification lives in [awesome-open-hardware-verification](https://github.com/ben-marshall/awesome-open-hardware-verification). PCB design workflows live in [awesome-pcb-workflow](https://github.com/piyushbag/awesome-pcb-workflow).

---

## 🚀 Quick Start

**Get a minimal open-source DVT lab stack running in under 5 minutes:**

```bash
# 1. Instrument control + VISA stack
pip install pymeasure pyvisa pyvisa-py

# 2. Lab board control + pytest integration
pip install labgrid pytest

# 3. Protocol capture and analysis
pip install scapy

# 4. Clone this repo for workflow guides and discovery config
git clone https://github.com/piyushbag/awesome-dvt-automation.git
cd awesome-dvt-automation
pip install -r requirements.txt
```

See [docs/labgrid-pytest-quickstart.md](docs/labgrid-pytest-quickstart.md) for a full pytest + labgrid bring-up walkthrough.

---

## 🔥 Featured This Month

| Tool               | What it does                                                                         | Stage                                          |
| ------------------ | ------------------------------------------------------------------------------------ | ---------------------------------------------- |
| 🏭 labgrid          | Python library for remote board-farm control with a pytest plugin for automated DUT tests. | [Lab Infra](#-lab-infrastructure--board-farms) |
| ▶️ OpenTAP          | Cross-platform open-source test sequencer with a plugin ecosystem for instruments and result listeners. | [Execution](#️-test-execution--sequencing) |
| 🐍 PyMeasure        | Python instrument drivers for Keysight, Tektronix, R&S, and other SCPI/LXI benches.  | [Instruments](#-instrument-control--measurement) |
| 🔍 ocp-diag-core    | Portable OCP diagnostics framework for platform health checks across heterogeneous hardware. | [Diagnostics](#-platform-diagnostics--fleet-ops) |
| ✅ pytest           | De facto Python test runner — pairs with labgrid fixtures and hardware markers for lab CI. | [Execution](#️-test-execution--sequencing) |

> 📬 **Watch this repo** to get notified when new tools are added each month. Discovery runs automatically on the 1st via [monthly automation](.github/MONTHLY_AUTOMATION.md) (opens a PR; Mergify merges when CI passes).

---

## 🗺 Workflow Map

```text
┌──────────────────────────────────────────────────────────────────────┐
│              POST-SILICON VALIDATION WORKFLOW                        │
├──────────────────────────────────────────────────────────────────────┤
│                                                                      │
│  📋 Test Planning & Coverage Traceability                            │
│       │                                                              │
│       ▼                                                              │
│  🏭 Lab Infrastructure & Board Farms                                 │
│       │                                                              │
│       ▼                                                              │
│  🔌 Instrument Control & Measurement (SCPI / LXI / VISA)             │
│       │                                                              │
│       ▼                                                              │
│  🚀 Silicon Bring-up & Boot (JTAG, UART, BMC, firmware)              │
│       │                                                              │
│       ▼                                                              │
│  📡 Protocol & Interface Validation (PCIe, Ethernet, I2C, …)       │
│       │                                                              │
│       ▼                                                              │
│  📶 SerDes & High-Speed SI (link training, eye, compliance)          │
│       │                                                              │
│       ▼                                                              │
│  ⚡ Power & Energy Validation                                        │
│       │                                                              │
│       ▼                                                              │
│  🌡️ Thermal & Environmental Stress                                   │
│       │                                                              │
│       ▼                                                              │
│  ▶️  Test Execution & Sequencing (OpenTAP, pytest, OpenHTF)          │
│       │                                                              │
│       ▼                                                              │
│  📊 Results, Triage & Dashboards                                     │
│       │                                                              │
│       ▼                                                              │
│  🔄 CI/CD & Hardware Regression                                      │
│       │                                                              │
│       ▼                                                              │
│  🤖 AI & Agentic Lab Automation                                      │
│                                                                      │
└──────────────────────────────────────────────────────────────────────┘
```

---

## 📂 Tools by Stage

### 📋 Test Planning & Coverage

_Define what to test, trace requirements to execution, and track coverage before silicon hits the bench._

| Tool                                                              | Description                                                                                       | Stack Integration              | License    |
| ----------------------------------------------------------------- | ------------------------------------------------------------------------------------------------- | ------------------------------ | ---------- |
| [📝 Doorstop](https://github.com/jacebrowning/doorstop)           | Git-native requirements management — trace test plans to design docs and validation artifacts.    | Markdown → CI reports          | MIT        |
| [🥝 Kiwi TCMS](https://github.com/kiwitcms/Kiwi)                  | Open-source test case management with API, plans, runs, and bug tracker integration.              | REST API, webhooks             | GPL-2.0    |
| [📋 Nitrate](https://github.com/Nitrate/Nitrate)                  | Fedora QA test-plan manager — cases, runs, and automation metadata in a Django web app.             | XML-RPC / REST API             | GPL-2.0    |
| [📊 texttest](https://github.com/texttest/texttest)               | Approval-test framework for capturing and diffing complex CLI and log output across regressions.    | CI diff artifacts              | LGPL-2.1   |
| [🗂️ Obsidian](https://obsidian.md)                                | Engineering notebook for test plans, bring-up notes, and lab runbooks with versioned vaults.      | Git sync                       | Free       |
| [🏗️ Mermaid](https://github.com/mermaid-js/mermaid)               | Diagram-as-code for validation architecture, state machines, and pipeline flowcharts in docs.     | Markdown in repo               | MIT        |

---

### 🏭 Lab Infrastructure & Board Farms

_Coordinate power, serial, JTAG, and remote access across a bench or distributed lab._

| Tool                                                              | Description                                                                                       | Stack Integration              | License    |
| ----------------------------------------------------------------- | ------------------------------------------------------------------------------------------------- | ------------------------------ | ---------- |
| [🏭 labgrid](https://github.com/labgrid-project/labgrid)          | Embedded board-control library with coordinator/exporter architecture and pytest plugin.          | pytest fixtures, YAML places   | LGPL-2.1   |
| [🌋 LAVA](https://github.com/Linaro/lava)                         | Linaro Automated Validation Architecture — distributed lab scheduling and device management.      | REST API, Django UI            | GPL-2.0    |
| [🔧 LAVA Dispatcher](https://github.com/Linaro/lava-dispatcher)   | Worker daemon that executes LAVA test jobs on lab devices with bootloader and deploy support.     | LAVA master API                | GPL-2.0    |
| [🐍 PyFixate](https://github.com/PyFixate/Fixate)                | Framework for hardware test fixtures — coordinate relays, power, and DUT interfaces in Python.    | pytest / standalone            | LGPL-3.0   |
| [🧪 labgrid-examples](https://github.com/labgrid-project/labgrid-examples) | Reference configs for common board-farm topologies and pytest patterns.                    | Copy-paste YAML targets        | LGPL-2.1   |
| [🔌 usbrelay](https://github.com/darrylb123/usbrelay)             | Control USB HID relay boards for remote power cycling from scripts or CI runners.                 | CLI / Python ctypes            | GPL-2.0    |

---

### 🔌 Instrument Control & Measurement

_Talk to scopes, analyzers, power supplies, and data-acquisition hardware programmatically._

| Tool                                                              | Description                                                                                       | Stack Integration              | License    |
| ----------------------------------------------------------------- | ------------------------------------------------------------------------------------------------- | ------------------------------ | ---------- |
| [🐍 PyMeasure](https://github.com/pymeasure/pymeasure)            | High-level Python instrument drivers with procedures, GUIs, and SCPI abstractions.              | OpenTAP plugins, pytest        | MIT        |
| [📡 PyVISA](https://github.com/pyvisa/pyvisa)                     | Python VISA bindings for GPIB, USB-TMC, LXI, and serial instrument communication.                 | Backend for PyMeasure          | MIT        |
| [🔌 pyvisa-py](https://github.com/pyvisa/pyvisa-py)               | Pure-Python VISA backend — no NI-VISA install required on Linux lab hosts.                        | PyVISA `@py` backend           | MIT        |
| [🌐 python-vxi11](https://github.com/python-ivi/python-vxi11)     | LXI/VXI-11 RPC client for LAN-connected bench instruments without vendor drivers.                 | Standalone SCPI transport      | MIT        |
| [🔬 linux-gpib](https://github.com/linux-gpib/linux-gpib)         | Kernel driver and userspace library for GPIB/IEEE-488 instrument buses on Linux.                  | PyVISA GPIB backend            | GPL-2.0    |
| [📊 usbtmc](https://github.com/alexforencich/usbtmc)              | USB Test & Measurement Class driver and utilities for Linux USB-TMC instruments.                    | PyVISA USB-TMC                 | MIT        |
| [🛠️ lxi-tools](https://github.com/lxi-tools/lxi-tools)           | CLI utilities for discovering and querying LXI instruments on the lab network.                      | SCPI discovery                 | GPL-3.0    |
| [📈 matplotlib](https://github.com/matplotlib/matplotlib)         | Plot instrument sweeps, eye diagrams, and pass/fail thresholds in automated reports.              | PyMeasure / pytest hooks       | PSF        |
| [🔢 NumPy](https://github.com/numpy/numpy)                        | Numerical arrays for captured waveforms, BER curves, and statistical pass/fail analysis.         | Foundation for lab scripts     | BSD        |

---

### 🚀 Silicon Bring-up & Boot

_Reset, flash, and debug silicon through JTAG, serial consoles, and firmware loaders._

| Tool                                                              | Description                                                                                       | Stack Integration              | License    |
| ----------------------------------------------------------------- | ------------------------------------------------------------------------------------------------- | ------------------------------ | ---------- |
| [🔌 OpenOCD](https://github.com/openocd-org/openocd)             | Open On-Chip Debugger — JTAG/SWD for CPU, FPGA, and SoC bring-up and boundary-scan access.        | labgrid JTAGDriver             | GPL-2.0    |
| [🔍 UrJTAG](http://urjtag.org)                                     | Universal JTAG boundary-scan tool with BSDL support for interconnect and chain debug.             | Standalone CLI                 | GPL-2.0    |
| [💾 flashrom](https://github.com/flashrom/flashrom)               | Identify, read, write, and verify flash ROM chips on boards during firmware bring-up.             | labgrid flash scripts          | GPL-2.0    |
| [📱 fastboot](https://android.googlesource.com/platform/system/core/+/refs/heads/main/fastboot) | Android-style USB flashing protocol for bootloaders and partition images.                  | CLI / libfastboot              | Apache-2.0 |
| [🐧 barebox](https://github.com/barebox/barebox)                  | Bootloader with sandbox and hardware targets — labgrid ships BareboxStrategy for auto-boot.       | labgrid Strategy               | GPL-2.0    |
| [📟 minicom](https://salsa.debian.org/minicom-team/minicom)       | Serial terminal for interactive console bring-up and scripted expect-style sessions.              | labgrid SerialDriver           | GPL-2.0    |
| [🔬 pyBSL](https://github.com/nwidger/pyBSL)                      | Python boundary-scan library for board-level interconnect and chain validation.                 | Custom pytest                  | MIT        |
| [🛠️ OpenFPGALoader](https://github.com/trabucayre/openFPGALoader) | Program FPGAs and CPLDs over JTAG, SPI, or Cypress USB — useful for prototype silicon bring-up.   | CLI in labgrid hooks           | Apache-2.0 |

---

### 📡 Protocol & Interface Validation

_Verify PCIe, Ethernet, I2C, and other interfaces at the system level after silicon integration._

| Tool                                                              | Description                                                                                       | Stack Integration              | License    |
| ----------------------------------------------------------------- | ------------------------------------------------------------------------------------------------- | ------------------------------ | ---------- |
| [🦅 scapy](https://github.com/secdev/scapy)                       | Craft, inject, and dissect network packets for L2–L7 protocol validation and fuzzing.             | pytest + pcap                  | GPL-2.0    |
| [🌊 Wireshark](https://gitlab.com/wireshark/wireshark)            | Industry-standard protocol analyzer with dissectors for Ethernet, PCIe TLP (via plugins), and more. | pcap export from tests         | GPL-2.0    |
| [📡 iperf3](https://github.com/esnet/iperf)                       | Measure TCP/UDP throughput and loss for networking silicon line-rate validation.                  | pytest subprocess              | BSD-3-Clause |
| [🌐 netperf](https://github.com/HewlettPackard/netperf)           | RFC-style network performance benchmarking — latency, throughput, and burst tests.                | Remote client/server           | GPL-2.0    |
| [⚡ DPDK testpmd](https://github.com/DPDK/dpdk)                   | Poll-mode driver test app for high-speed NIC validation, forwarding, and stats.                   | Bare-metal / VM DUT            | BSD-3-Clause |
| [📦 pktgen-dpdk](https://github.com/pktgen/Pktgen-DPDK)           | High-packet-rate traffic generator for stress-testing network ASICs and switch silicon.           | Pairs with DPDK testpmd        | GPL-2.0    |
| [🔧 i2c-tools](https://git.kernel.org/pub/scm/utils/i2c-tools/i2c-tools.git) | Userspace utilities for I2C/SMBus bus probing, register peek/poke, and EEPROM access.      | Shell / Python smbus2          | GPL-2.0    |
| [🐍 smbus2](https://github.com/kplinde/smbus2)                    | Python SMBus/I2C access for PMIC, sensor, and EEPROM validation on Linux hosts.                   | pytest on DUT                  | MIT        |
| [💾 spd-tools](https://github.com/einhugur/spd-tools)             | Parse and validate DDR SPD EEPROM contents against JEDEC profiles during memory bring-up.         | CLI                            | GPL-2.0    |
| [🔬 nvmemi-cli](https://github.com/linux-nvme/nvmemi-cli)          | NVMe Management Interface CLI for SSD and storage-controller validation over SMBus/I2C.           | Platform BMC paths             | GPL-2.0    |

---

### 📶 SerDes & High-Speed Signal Integrity

_Validate high-speed links, eye diagrams, and compliance after silicon integration._

| Tool                                                              | Description                                                                                       | Stack Integration              | License    |
| ----------------------------------------------------------------- | ------------------------------------------------------------------------------------------------- | ------------------------------ | ---------- |
| [📡 scikit-rf](https://github.com/scikit-rf/scikit-rf)            | Python RF/microwave analysis — S-parameters, de-embedding, calibration, and network synthesis.    | NumPy + instrument CSV         | BSD        |
| [🌊 serdes-validation-framework](https://github.com/muditbhargava66/serdes-validation-framework) | Open Python framework for PCIe/USB4/Ethernet SerDes validation with pytest and mock modes. | pytest markers `hardware`      | MIT        |
| [📊 sigrok](https://sigrok.org)                                   | Open-source logic analyzer stack with 100+ protocol decoders for parallel bus debug.              | PulseView GUI, Python bindings | GPL-3.0    |
| [👁️ PulseView](https://github.com/sigrokorg/sigrok-cli)           | GUI for sigrok — capture and decode high-speed parallel and serial buses on the bench.            | sigrok CLI                     | GPL-3.0    |

---

### ⚡ Power & Energy Validation

_Measure rail efficiency, PMIC behavior, and power-state transitions on real silicon._

| Tool                                                              | Description                                                                                       | Stack Integration              | License    |
| ----------------------------------------------------------------- | ------------------------------------------------------------------------------------------------- | ------------------------------ | ---------- |
| [⚡ powerstat](https://github.com/rr-wfm/powerstat)              | Sample RAPL and sysfs power counters on Linux for CPU and platform energy measurements.             | Shell / cron in regression     | GPL-3.0    |
| [🔋 powertop](https://github.com/fenrus75/powertop)               | Identify software wakeups and C-state residency — useful for power-debug during validation.       | DUT Linux host                 | GPL-2.0    |
| [📊 turbostat](https://github.com/torvalds/linux/tree/master/tools/power/x86/turbostat) | Intel turbostat for package power, frequency, and thermal telemetry on x86 DUTs.          | Kernel tools on DUT            | GPL-2.0    |
| [🐍 pyRAPL](https://github.com/powerapi-ng/pyRAPL)                | Python bindings for Intel RAPL energy counters — scriptable power sweeps in pytest.               | pytest on Linux DUT            | MIT        |

---

### 🌡️ Thermal & Environmental Stress

_Burn-in, thermal throttling validation, and environmental stress beyond nominal conditions._

| Tool                                                              | Description                                                                                       | Stack Integration              | License    |
| ----------------------------------------------------------------- | ------------------------------------------------------------------------------------------------- | ------------------------------ | ---------- |
| [🔥 stress-ng](https://github.com/ColinIanKing/stress-ng)         | Stress CPU, memory, I/O, and cache subsystems to provoke thermal and reliability failures.        | pytest subprocess on DUT       | GPL-2.0    |
| [🌡️ lm-sensors](https://github.com/lm-sensors/lm-sensors)       | Hardware monitoring sensors for temperature, voltage, and fan speeds on Linux platforms.            | sysfs + labgrid polling        | GPL-2.0    |
| [💾 memtester](https://github.com/jnavila/memtester)              | Userspace memory stress tester for DRAM margin and thermal soak campaigns.                        | Long-run soak jobs             | GPL-2.0    |
| [💿 fio](https://github.com/axboe/fio)                            | Flexible I/O tester for storage and memory bandwidth stress under thermal load.                   | pytest + JSON output           | GPL-2.0    |

---

### ▶️ Test Execution & Sequencing

_Orchestrate multi-step validation campaigns with pass/fail gates and structured results._

| Tool                                                              | Description                                                                                       | Stack Integration              | License    |
| ----------------------------------------------------------------- | ------------------------------------------------------------------------------------------------- | ------------------------------ | ---------- |
| [▶️ OpenTAP](https://github.com/opentap/opentap)                 | Open-source cross-platform test sequencer with plugin model for instruments and listeners.        | .NET + Python plugins          | MPL-2.0    |
| [✅ pytest](https://github.com/pytest-dev/pytest)                 | Python test framework with fixtures, markers, and plugins — the lab automation lingua franca.     | labgrid plugin                 | MIT        |
| [🏭 OpenHTF](https://github.com/google/openhtf)                   | Google's hardware test framework — phases, measurements, plugs, and station dashboards.             | gRPC / web frontend            | Apache-2.0 |
| [🤖 Robot Framework](https://github.com/robotframework/robotframework) | Keyword-driven acceptance-test framework used in production and R&D hardware stations.       | Python / Java libraries        | Apache-2.0 |
| [🔬 HardPy](https://github.com/everypinio/hardpy)                 | pytest-based test bench runner with browser UI and database-backed result storage.                | Web dashboard                  | MIT        |
| [📦 mats](https://github.com/slightlynybbled/mats)                | Manufacturing-oriented test environment for structured station tests and operator workflows.      | Station PCs                    | MIT        |
| [🔧 crappy](https://github.com/LaboratoireMecaniqueLille/crappy)  | Command and Real-time Acquisition in Parallelized Python — parallel hardware test orchestration.  | Multi-instrument sweeps        | GPL-3.0    |
| [🧪 tox](https://github.com/tox-dev/tox)                          | Multi-environment test orchestrator — matrix Python versions against shared lab fixtures.         | CI matrix                      | MIT        |

---

### 📊 Results, Triage & Dashboards

_Capture, search, and visualize validation output — the difference between data and decisions._

| Tool                                                              | Description                                                                                       | Stack Integration              | License    |
| ----------------------------------------------------------------- | ------------------------------------------------------------------------------------------------- | ------------------------------ | ---------- |
| [📈 Grafana](https://github.com/grafana/grafana)                  | Dashboard and alerting for time-series lab metrics — power, temp, throughput, error rates.        | InfluxDB / Prometheus          | AGPL-3.0   |
| [📊 InfluxDB](https://github.com/influxdata/influxdb)             | Time-series database for high-cardinality instrument and DUT telemetry during test runs.          | Grafana, OpenTAP listeners       | MIT        |
| [🔍 OpenSearch](https://github.com/opensearch-project/OpenSearch) | Search and analytics engine for log triage across large validation campaigns.                     | ELK-style pipelines            | Apache-2.0 |
| [📋 Allure](https://github.com/allure-framework/allure2)          | Rich HTML test reports from pytest/JUnit output — attachments, history, and failure trends.       | pytest --alluredir             | Apache-2.0 |
| [🎯 ReportPortal](https://github.com/reportportal/reportportal)   | AI-assisted test-report aggregation with defect clustering and historical analysis.               | pytest / Robot adapters        | Apache-2.0 |
| [📦 junitparser](https://github.com/weiwei/junitparser)           | Parse and merge JUnit XML from distributed lab runners into unified CI artifacts.                 | CI aggregation                 | Apache-2.0 |

---

### 🔄 CI/CD & Hardware Regression

_Run validation on every firmware build — self-hosted runners, artifacts, and gating._

| Tool                                                              | Description                                                                                       | Stack Integration              | License    |
| ----------------------------------------------------------------- | ------------------------------------------------------------------------------------------------- | ------------------------------ | ---------- |
| [⚙️ GitHub Actions](https://github.com/actions/runner)            | Self-hosted runners on lab VLANs execute pytest/labgrid jobs against physical DUTs.               | Hardware runner labels         | MIT        |
| [🔧 Buildbot](https://github.com/buildbot/buildbot)               | Continuous integration framework with custom workers — common in long-running hardware labs.     | Lab worker agents              | GPL-2.0    |
| [🌿 Zuul](https://github.com/zuul-ci/zuul)                      | Gating CI for multi-repo firmware + validation pipelines with speculative merge testing.          | OpenStack / kernel labs        | Apache-2.0 |
| [📦 artifacts](https://github.com/actions/upload-artifact)        | Store waveforms, logs, and junit XML from hardware jobs as versioned CI artifacts.                  | GitHub Actions                 | MIT        |
| [🐳 act](https://github.com/nektos/act)                           | Run GitHub Actions locally — dry-run lab workflows before pushing to self-hosted runners.         | Local dev                      | MIT        |

---

### 🔍 Platform Diagnostics & Fleet Ops

_Health checks, BMC telemetry, and fleet-wide diagnostics for production-like validation._

| Tool                                                              | Description                                                                                       | Stack Integration              | License    |
| ----------------------------------------------------------------- | ------------------------------------------------------------------------------------------------- | ------------------------------ | ---------- |
| [🔍 ocp-diag-core](https://github.com/opencomputeproject/ocp-diag-core) | Standardized OCP diagnostic routines for CPUs, memory, storage, and NICs.                     | JSON output → dashboards       | Apache-2.0 |
| [🛠️ ipmitool](https://github.com/ipmitool/ipmitool)              | Out-of-band power, sensor, and SEL access for server-class DVT platforms.                         | BMC scripts                    | BSD-3-Clause |
| [📋 dmidecode](https://github.com/dmidecode/dmidecode)            | Decode SMBIOS/DMI tables — verify BOM, DIMM layout, and board identity in regression.             | DUT shell                      | GPL-2.0    |
| [🔬 lshw](https://github.com/lyonel/lshw)                         | Detailed hardware inventory report — buses, NUMA, and device tree for bring-up sanity checks.     | JSON output (`-json`)          | GPL-2.0    |
| [🌐 Redfish](https://github.com/DMTF/python-redfish-library)    | RESTful BMC API for thermal, power, and firmware inventory on modern platforms.                   | Out-of-band validation         | BSD-3-Clause |
| [📡 ethtool](https://git.kernel.org/pub/scm/network/ethtool/ethtool.git) | Query and configure Ethernet NIC registers, link modes, and statistics.                    | Network DVT scripts            | GPL-2.0    |

---

### 🤖 AI & Agentic Lab Automation

_Let agents and LLMs handle log triage, report parsing, and orchestration — not replace instruments._

| Tool                                                              | Description                                                                                       | Stack Integration              | License    |
| ----------------------------------------------------------------- | ------------------------------------------------------------------------------------------------- | ------------------------------ | ---------- |
| [🤖 LangChain](https://github.com/langchain-ai/langchain)         | Compose LLM chains for parsing unstructured lab logs and suggesting failure buckets.            | pytest log hooks               | MIT        |
| [📓 Jupyter](https://github.com/jupyter/notebook)                 | Interactive notebooks for exploratory validation analysis and waveform post-processing.         | PyMeasure / NumPy              | BSD        |
| [🔧 pydantic-ai](https://github.com/pydantic/pydantic-ai)         | Structured LLM outputs for extracting measurements and pass/fail fields from report PDFs.         | Triage pipelines               | MIT        |
| [📊 pandas](https://github.com/pandas-dev/pandas)                 | Tabular analysis of CSV instrument exports, BOM correlation, and regression diffs.                | Report generation              | BSD        |
| [🐍 pytest-regressions](https://github.com/biojppm/pytest-regressions) | Data regression testing for numerical instrument captures across firmware builds.            | Golden-file workflows          | MIT        |

---

### 🎓 Learning Resources

#### Standards & Reference

| Resource                                                                   | Description                                                                            |
| -------------------------------------------------------------------------- | -------------------------------------------------------------------------------------- |
| [📏 OCP Specifications](https://www.opencompute.org/documents)             | Open Compute platform specs — diagnostics, thermal, and mechanical validation baselines. |
| [📡 PCI-SIG](https://pcisig.com/specifications)                            | PCIe compliance and electrical specifications for post-silicon link validation.        |
| [🔬 Wilson Research Group](https://www.wilsonresearch.com/)                | Industry surveys on verification and validation methodology — context for tool gaps.   |

#### Courses & Community

| Resource                                                             | Description                                                                       |
| -------------------------------------------------------------------- | --------------------------------------------------------------------------------- |
| [💬 r/embedded](https://reddit.com/r/embedded)                       | Bring-up, lab automation, and embedded validation Q&A.                              |
| [🌐 EEVblog Forum](https://www.eevblog.com/forum/)                   | Veteran EE community — bench instruments, test fixtures, and debug.               |
| [📖 OpenTAP Documentation](https://opentap.io/documentation)         | Official guides for building instrument plugins and result listeners.             |
| [🏭 labgrid Read the Docs](https://labgrid.readthedocs.io)           | Board-farm setup, strategies, and pytest integration tutorials.                   |
| [📋 Pre-silicon verification list](https://github.com/ben-marshall/awesome-open-hardware-verification) | Companion list for RTL/HDL verification before tape-out.              |
| [🖥 PCB workflow list](https://github.com/piyushbag/awesome-pcb-workflow) | Companion list for board-level design through fabrication and test.        |

---

## 🔌 Stack Integration Cheatsheet

Quick reference for plugging common lab stacks into the open-source ecosystem:

```text
OpenTAP sequencer   ──(TestStep plugins)──────▶  PyMeasure / SCPI instruments
pytest runner       ──(labgrid fixtures)───────▶  Remote board farm / power control
PyVISA / LXI        ──(SCPI strings)───────────▶  Scopes, analyzers, supplies
labgrid Strategy    ──(boot state machine)─────▶  U-Boot / barebox / Linux shell
ocp-diag-core       ──(JSON results)───────────▶  Grafana / OpenSearch dashboards
OpenHTF phases      ──(measurements + plugs)───▶  Station UI + cloud upload
GitHub Actions      ──(self-hosted runner)─────▶  pytest on lab VLAN DUTs
```

| Enterprise Pattern | Open-Source Equivalent        | Integration Guide                                      |
| ------------------ | ----------------------------- | ------------------------------------------------------ |
| TestStand / LabVIEW | OpenTAP + PyMeasure          | [docs/opentap-integration.md](docs/opentap-integration.md) |
| Custom board farm   | labgrid + pytest             | [docs/labgrid-pytest-quickstart.md](docs/labgrid-pytest-quickstart.md) |
| SCPI instruments    | PyVISA + PyMeasure           | [docs/scpi-instrument-patterns.md](docs/scpi-instrument-patterns.md) |
| Manual regression   | GitHub Actions self-hosted   | [docs/git-for-hardware-labs.md](docs/git-for-hardware-labs.md) |

> Full integration guides → [`docs/`](docs/)

---

## ⭐ Star History

[![Star History Chart](https://api.star-history.com/svg?repos=piyushbag/awesome-dvt-automation&type=Date)](https://star-history.com/#piyushbag/awesome-dvt-automation&Date)

> Star the repo to get notified when new tools are added, and to help other validation engineers find this resource.

---

<div align="center">

<img src="https://raw.githubusercontent.com/andreasbm/readme/master/assets/lines/rainbow.png" alt="banner" width="100%">

Built with ❤️ for validation engineers, by validation engineers.

[⭐ Star](https://github.com/piyushbag/awesome-dvt-automation/stargazers) &nbsp;·&nbsp;
[🍴 Fork](https://github.com/piyushbag/awesome-dvt-automation/fork) &nbsp;·&nbsp;
[🐛 Report an Issue](https://github.com/piyushbag/awesome-dvt-automation/issues/new/choose) &nbsp;·&nbsp;
[📬 Submit a Tool](https://github.com/piyushbag/awesome-dvt-automation/issues/new?template=add-tool.md)

</div>
