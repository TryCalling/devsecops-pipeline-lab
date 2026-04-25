# Security Controls

## Application controls
- Security headers middleware
- Request ID propagation
- Health endpoints for controlled readiness and liveness checks
- Structured JSON logging

## Container controls
- Non-root runtime user
- Read-only root filesystem in Kubernetes
- Dropped Linux capabilities
- No privilege escalation

## Kubernetes controls
- Dedicated namespace
- Minimal service account with token mounting disabled
- NetworkPolicy to reduce east-west traffic
- PodDisruptionBudget and HPA for resilience
