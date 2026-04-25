# Architecture

```mermaid
flowchart LR
    DEV["Developer"] --> PR["Pull Request"]
    PR --> GA["GitHub Actions DevSecOps Pipeline"]
    GA --> Q["Quality Gates\nruff, mypy, pytest"]
    GA --> SAST["Security Gates\nbandit, pip-audit, gitleaks"]
    GA --> IAC["IaC and Container Gates\ncheckov, trivy"]
    IAC --> SBOM["SBOM Artifact"]
    IAC --> IMG["Hardened Container Image"]
    IMG --> K8S["Kubernetes Deployment"]
    K8S --> MET["Metrics and Health Endpoints"]
```

The lab demonstrates how a secure delivery pipeline can combine software quality, code scanning, dependency checks, secret detection, IaC validation, container scanning, and deployment hardening.
