# Pipeline Stages

## Quality
- Ruff for linting
- Mypy for type safety
- Pytest for automated tests

## SAST and dependency security
- Bandit for Python static analysis
- Pip Audit for dependency vulnerability checks
- Dependency Review for pull requests

## Secrets and IaC
- Gitleaks for hard-coded secret detection
- Checkov for Dockerfile and Kubernetes policy scanning

## Container security and supply chain
- Docker image build
- Trivy filesystem and image scans
- SBOM generation with Anchore
- Optional CodeQL workflow for code scanning
