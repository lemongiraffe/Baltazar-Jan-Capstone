# Jan's Python Tool Kit

## Overview

This is a menu-driven Python toolkit for authorized lab scanning, baseline port auditing, and Fernet file encryption for sensitive files.

## Features and Modules

This toolkit features a single entry point with a main menu, category submenus, and exit options via `toolkit.py`.

- **`nmap_scanner.py`**: Wraps `nmap`, validates target IPs and ports, and saves the scan to an output file.
- **`port_auditor.py`**: Parses Nmap scan output files, compares the ports against an allowed-ports baseline provided by the user, flags unexpected/high-risk ports, and appends timestamped reports to an audit log.
- **`fernet_crypto.py`**: Lets you generate Fernet keys to use on files you want to encrypt and decrypt.

> **Note:** UDP scans require root privileges.

## Prerequisites

- **OS:** Kali Linux or Parrot OS with Python 3
- **External Tool:** `nmap`
- **Python Packages:** `cryptography` (in `requirements.txt`)

## Installation

1. Download the `.zip` file onto your machine.
2. Unzip the file.
3. Install the dependencies:

```bash
sudo apt update && sudo apt install -y nmap python3-venv
sudo apt update && sudo apt install -y python3-cryptography
```

## Instructions and Usage Example

**Normal run** (mainly for TCP scans):

```bash
python3 toolkit.py
```

**Running UDP scans:**

```bash
sudo python3 toolkit.py
```

### Quick Example

1. Enter an IP and the ports to scan and save to `results.txt`.
2. Audit `results.txt` against allowed ports (e.g., `80`) and save to `audit.log`.
3. Generate `secret.key`, encrypt `audit.log` to `audit.enc`, and decrypt it back to verify.

---

> **!DISCLAIMER!**
> **THIS TOOL IS STRICTLY FOR AUTHORIZED LAB TESTING ONLY. DO NOT USE IT ON ANY PUBLIC NETWORKS.**
