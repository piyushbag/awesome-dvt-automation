# labgrid + pytest Quickstart

Get a minimal post-silicon validation loop running: power-cycle a DUT, open a serial console, run a pytest, capture pass/fail.

## Prerequisites

- Linux lab host on the same network as your DUT
- USB-serial or remote console access
- Optional: USB relay for power cycling

```bash
pip install labgrid pytest
```

## 1. Define a target

Create `places.yaml`:

```yaml
targets:
  main:
    resources:
      RemotePlace:
        name: dut-bench-01
      NetworkService:
        address: 192.168.1.50
        port: 22
        username: root
    drivers:
      SSHDriver:
        timeout: 30.0
```

For local bench testing without a coordinator, use a simplified `local.yaml` with `SerialDriver` and `USBPowerDriver` per [labgrid documentation](https://labgrid.readthedocs.io/en/latest/getting_started.html).

## 2. Write a pytest

```python
import pytest


@pytest.fixture
def target(labgrid_session):
    return labgrid_session.get_target("main")


def test_boot_login(target):
    target.activate("SSHDriver")
    stdout = target.get_driver("SSHDriver").run("uname -a")
    assert "Linux" in stdout
```

## 3. Run

```bash
pytest --lg-env places.yaml -v
```

## 4. Mark hardware-only tests

```python
import pytest

pytestmark = pytest.mark.hardware


def test_line_rate_iperf(target):
    ...
```

Skip on CI runners without DUTs:

```bash
pytest -m "not hardware"
```

## Next steps

- Add a `Strategy` for automatic U-Boot → Linux boot ([labgrid strategies](https://labgrid.readthedocs.io/en/latest/overview.html))
- Wire into GitHub Actions with a [self-hosted runner](git-for-hardware-labs.md) on the lab VLAN
- Pair with [PyMeasure](scpi-instrument-patterns.md) for instrument captures in the same pytest session
