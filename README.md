# Network Scanner

A small, beginner-friendly Python project for learning how TCP host discovery,
port scanning, and basic banner grabbing work. It uses Python's standard
library for scanning and `pytest` for its tests.

> **Only scan systems and networks that you own or have explicit permission to
> test.** If you do not have an authorized lab network, you can run the scanner
> against your own computer with `127.0.0.1/32`. The automated tests use mocked
> socket connections and do not scan a network.

## What it does

1. Checks each address in a CIDR range by attempting TCP connections to ports
   80, 443, 22, 445, and 139.
2. For hosts it considers responsive, checks a short built-in list of common
   TCP ports.
3. Displays open ports with simple service labels and attempts to read a
   banner. For HTTP and HTTP-Alt it sends a basic `HEAD /` request.

This is a learning prototype, not a replacement for a mature scanner. Host
discovery is based on TCP connection attempts, so firewalls, timeouts, and
network configuration can cause missed hosts or inaccurate results. The
service labels come from port numbers; the tool does not verify service
versions. It scans TCP only, and the ports checked by the command-line tool
are currently fixed in the source.

## Requirements

- Python 3
- `pytest` to run the tests

The scanner itself has no third-party runtime dependencies.

## Setup

From the project directory, create and activate a virtual environment:

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install pytest
```

On Windows PowerShell, activate it with:

```powershell
.venv\Scripts\Activate.ps1
```

## Run a scan

Pass the authorized network range in CIDR notation:

```bash
python main.py 192.168.1.0/24
```

To check only your own computer:

```bash
python main.py 127.0.0.1/32
```

The command prints the hosts it considers live and any open common ports it
finds. A host may still be reachable even if the scanner does not report it;
for example, its firewall may block the ports used for discovery.

## Run the tests

```bash
python -m pytest -q
```

The tests check the service-port mapping and use `unittest.mock` to simulate
socket connection outcomes. They are repeatable and do not send traffic to
real hosts.

## Project files

- `main.py` — command-line entry point and output.
- `scanner.py` — host discovery, TCP port checks, and basic banner reads.
- `test_scanner.py` — unit tests, including offline mocked socket tests.
