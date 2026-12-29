# Secure IT Ops Toolkit

Open-source toolkit for IT support, systems administration, network diagnostics, and security operations for small teams and SMBs.

![CI](https://github.com/luminous1/secure-it-ops-toolkit/actions/workflows/ci.yml/badge.svg)
![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)
![Python](https://img.shields.io/badge/python-3.10%2B-blue.svg)

## Why this exists
Small organisations face the same outages, account issues, network faults, and security incidents as large enterprises, without enterprise tooling or budgets. Secure IT Ops Toolkit turns recurring support work into repeatable, documented, testable checks.

## Features
- System health checks: disk, memory, uptime, services
- Network diagnostics: DNS, TCP ports, gateway, public IP
- Security baseline checks: password policy hints, open ports, TLS expiry
- User and access audit helpers
- Incident report generator (Markdown)
- PowerShell scripts for Windows support
- Python CLI with JSON output for automation
- Unit tests and GitHub Actions CI

## Quick start
```bash
python3 -m secure_it_ops.cli health
python3 -m secure_it_ops.cli network --host example.com --port 443
python3 -m secure_it_ops.cli tls --host example.com
python3 -m secure_it_ops.cli report --title "Network outage" --severity high
```

## Use cases
- MSP and helpdesk triage
- SMB security baseline reviews
- New starter / leaver access audits
- Incident documentation
- Training junior IT support engineers

## Roadmap
- Microsoft 365 / Entra ID audit checks
- Active Directory stale account finder
- Firewall rule review helper
- Backup verification checklist generator
- SOC triage playbooks

## Contributing
See CONTRIBUTING.md. Issues and pull requests welcome.

## Security
See SECURITY.md. Review scripts before production use. No telemetry, no data collection.

## Licence
MIT
