# InfraAgent

**InfraAgent** is a Python-based infrastructure triage agent designed to collect container evidence, identify operational problems, and help explain their likely causes.

The project starts with Docker and is designed to support Kubernetes in the future.

## Current Status

**Phase 1 – Docker Read-Only Collection**

The initial Docker collection layer is implemented and has been tested against two Docker hosts.

Currently implemented:

- Connect to Docker Engine using the Docker SDK.
- Discover running and stopped containers.
- Collect container metadata and runtime state.
- Capture exit codes, restart counts, OOM status and health-check status.
- Retrieve the last 50 container log lines where supported.
- Continue collection when Docker log retrieval returns an API error.
- Map collected information into structured `ContainerSnapshot` objects.

## Architecture

```text
infra-agent/
├── src/
│   └── infra_agent/
│       ├── analysis/       # Evidence analysis and findings
│       ├── application/   # Investigation workflow
│       ├── collectors/    # Infrastructure data collection
│       ├── domain/        # Core data models
│       ├── reporting/     # Investigation reports
│       └── cli.py         # Command-line interface
├── README.md
└── pyproject.toml
```

The intended workflow is:

```text
Infrastructure
      |
      v
   Collectors
      |
      v
  Domain Models
      |
      v
   Analysis
      |
      v
  Application
      |
      v
   Reporting
```

## Requirements

- Python 3.10 or newer
- Docker Engine
- Access to the Docker Engine API
- Python Docker SDK

## Setup

Clone the repository:

```bash
git clone -b feat/docker-readonly-triage https://github.com/bezosonfleek/infra-agent.git
cd infra-agent
```

Create and activate a virtual environment:

```bash
python3 -m venv .venv
source .venv/bin/activate
```

Install the Docker SDK:

```bash
python3 -m pip install docker
```

## Running the Collector

Run the current collector directly:

```bash
PYTHONPATH=src python3 -c '
from infra_agent.collectors.docker import collect_containers

containers = collect_containers()

print(f"Collected {len(containers)} containers")

for container in containers:
    print(f"\n{container.name}")
    print(f"  Image: {container.image}")
    print(f"  Status: {container.status}")
    print(f"  Exit code: {container.exit_code}")
    print(f"  Restarts: {container.restart_count}")
    print(f"  OOM killed: {container.oom_killed}")
    print(f"  Health: {container.health}")
    print(f"  Logs collected: {len(container.logs)}")
'
```

The collector is read-only. It retrieves information from Docker without starting, stopping, modifying or deleting containers.

## Current Limitations

- Deterministic analysis rules are not yet implemented.
- Findings and root-cause hypotheses are not yet generated.
- No completed reporting workflow or CLI command yet.
- Log availability depends on the configured Docker logging driver.
- Ollama-powered reasoning is planned but not yet integrated.
- Kubernetes collection and controlled remediation are future milestones.

## Roadmap

1. Implement deterministic container analysis.
2. Generate structured findings and severity levels.
3. Build the investigation workflow and reporting layer.
4. Add an operator-friendly CLI.
5. Integrate Ollama for evidence correlation and root-cause reasoning.
6. Introduce Kubernetes collection.
7. Develop policy-controlled remediation.

## Design Principles

- Read-only investigation before remediation.
- Structured evidence instead of unverified assumptions.
- Deterministic collection and execution.
- AI-assisted reasoning with controlled actions.
- Modular architecture that supports additional infrastructure platforms.

---

**Project:** InfraAgent  
**Repository:** https://github.com/bezosonfleek/infra-agent