# devsecops-pipeline-lab

Production-style DevSecOps pipeline lab with a secure FastAPI service, CI/CD security gates, SBOM generation, and Kubernetes deployment assets.

## Why this repo exists

This project is designed to demonstrate a realistic DevSecOps delivery workflow instead of just a small app or a single CI job. It shows how security controls can be added across the pipeline:

- code quality and testing
- static analysis and dependency security
- secret detection
- container image hardening and scanning
- Kubernetes manifest validation and secure defaults
- SBOM generation and security reporting

## What it includes

- Secure sample FastAPI service with health, metrics, request IDs, and security headers
- GitHub Actions DevSecOps pipeline
- CodeQL workflow
- Jenkinsfile example for teams still using Jenkins
- Docker and Docker Compose setup
- Kubernetes manifests with security-focused defaults
- Gitleaks, Checkov, Trivy, and SBOM configuration
- Architecture and pipeline documentation

## Pipeline stages

1. `ruff`, `mypy`, `pytest`
2. `bandit`, `pip-audit`, dependency review
3. `gitleaks` secrets scanning
4. `checkov` for Dockerfile and Kubernetes policy checks
5. Docker build
6. `trivy` filesystem and image scanning
7. SBOM generation with Anchore
8. Optional CodeQL analysis

## Architecture

```mermaid
flowchart LR
    DEV["Developer"] --> PR["Pull Request"]
    PR --> PIPE["DevSecOps Pipeline"]
    PIPE --> QA["Quality Gates"]
    PIPE --> SEC["Security Gates"]
    SEC --> IMG["Hardened Image"]
    IMG --> K8S["Secure Kubernetes Deployment"]
    SEC --> SBOM["SBOM + SARIF Reports"]
```

## Quick start

### Local setup

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install --upgrade pip
pip install -e '.[dev]'
ruff check .
mypy src
pytest
```

### Run the service

```bash
uvicorn devsecops_pipeline_lab.api:app --reload
```

### Run with Docker Compose

```bash
docker compose up --build
```

## Available endpoints

- `GET /`
- `GET /api/v1/health/live`
- `GET /api/v1/health/ready`
- `GET /api/v1/info`
- `GET /metrics`

## Security features in the sample app

- `X-Content-Type-Options: nosniff`
- `X-Frame-Options: DENY`
- `Content-Security-Policy`
- `Strict-Transport-Security`
- Request ID propagation
- Structured logging

## Kubernetes highlights

- non-root container
- dropped Linux capabilities
- no privilege escalation
- read-only root filesystem
- disabled service account token mounting
- network policy
- HPA and PodDisruptionBudget

## Repo structure

```text
.
|-- .github/workflows/
|-- config/
|-- docs/
|-- infra/kubernetes/
|-- scripts/
|-- src/devsecops_pipeline_lab/
|   |-- api.py
|   |-- config.py
|   |-- logging_config.py
|   `-- security.py
`-- tests/
```

## Why it helps your CV

This repo gives you a stronger story for DevSecOps or Junior DevOps interviews because it shows:

- CI/CD thinking
- security tooling awareness
- container and Kubernetes hardening
- observability basics
- practical documentation and operations mindset

## Next improvements

- Add signed container provenance and Cosign verification
- Add OPA/Conftest policy tests for Kubernetes manifests
- Add Argo CD deployment workflow for GitOps promotion
- Add Slack or Telegram alerts for pipeline failures
