# System Architecture

```mermaid
flowchart TD
    U[User / Client] --> API[Flask REST API]

    API --> R[(Redis)]
    API --> Q[RQ Job Queue]

    Q --> W[Background Worker]
    W --> R

    W --> S[Video Generation Simulation]

    W --> C[Credit Reconciliation]
    C --> R

    API --> P[Prometheus Metrics]
    P --> G[Grafana Dashboard]

    L[Locust Load Testing] --> API

    GH[GitHub Actions CI/CD] --> T[Credit Tests]
    GH --> A[Dependency Security Scan]
```

## Main Components

- Flask API receives requests and returns job IDs.
- Redis stores queued jobs and credit balances.
- RQ worker processes video generation jobs.
- Credit reconciliation handles successful and failed jobs.
- Prometheus collects application metrics.
- Grafana displays monitoring dashboards.
- Locust tests API performance.
- GitHub Actions runs automated tests and security scans.