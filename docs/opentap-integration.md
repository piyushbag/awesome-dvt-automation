# OpenTAP Integration Guide

OpenTAP is the open-source test sequencer most teams reach for when replacing proprietary executives (TestStand, LabVIEW sequences, custom C# runners).

## Architecture

```text
OpenTAP Engine
  ├── TestSteps (your validation logic)
  ├── Instrument plugins (SCPI via PyMeasure or native .NET)
  ├── Result listeners (JSON, CSV, database, Grafana)
  └── CLI / REST API for CI triggers
```

## Minimal workflow

1. Install OpenTAP from [opentap.io](https://opentap.io)
2. Install the `Python` and `REST` packages from the package repository
3. Create a TestPlan that chains TestSteps: setup → measure → limit check → teardown
4. Export results via a listener plugin to your dashboard stack

## Pairing with PyMeasure

Use OpenTAP for sequencing and pass/fail gates; use PyMeasure inside Python TestSteps for instrument I/O:

```python
from pymeasure.instruments.keithley import Keithley2400

source = Keithley2400("GPIB::24")
source.apply_voltage()
source.source_voltage = 3.3
source.enable_source()
current = source.current
```

Wrap this in an OpenTAP Python TestStep that writes `Measurement` objects to the result stream.

## CI/CD trigger

```bash
tap run "Validation/TestPlan.TapPlan" -x ResultListeners.JsonPath=/tmp/results.json
```

Parse `results.json` in GitHub Actions or Buildbot for merge gating.

## When to use OpenTAP vs pytest + labgrid

| Pattern | Prefer |
| ------- | ------ |
| Multi-instrument sequences with formal test executive | OpenTAP |
| Board bring-up, boot strategies, firmware flash | pytest + labgrid |
| Mixed station (instruments + DUT control) | OpenTAP TestSteps calling labgrid via subprocess |

See also: [Stack Integration Cheatsheet](../README.md#-stack-integration-cheatsheet)
