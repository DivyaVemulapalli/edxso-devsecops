# DevSecOps Video Generation Platform

## Project Overview

This project demonstrates a DevSecOps-enabled video generation platform using asynchronous background processing, Redis-based credit management, containerization, monitoring, load testing, and automated security checks.

## Architecture

- **Flask:** REST API for video generation, job status, and credit balance.
- **Redis:** Job queue and credit storage.
- **RQ Worker:** Processes background video generation jobs.
- **Docker Compose:** Runs the application services.
- **Prometheus:** Collects application metrics.
- **Grafana:** Visualizes monitoring metrics.
- **Locust:** Performs load testing.
- **GitHub Actions:** Automates dependency security scanning and credit tests.

## Key Features

- Asynchronous video generation using Redis Queue.
- Retry mechanism for failed background jobs.
- Atomic credit reservation and reconciliation using Redis Lua scripts.
- Duplicate credit deduction and refund prevention.
- Dockerized application services.
- Prometheus and Grafana monitoring.
- Locust-based load testing.
- Automated CI pipeline with pip-audit.

## Project Structure

```text
app/                  Flask application and credit logic
worker/               Background worker
tests/                Credit tests
monitoring/            Prometheus configuration and alerts
docs/                  Reports and documentation
.github/workflows/     GitHub Actions pipeline
Dockerfile
compose.yaml
requirements.txt
locustfile.py
config.py
.env.example
```

## Run Locally

### 1. Clone the repository

```bash
git clone https://github.com/DivyaVemulapalli/edxso-devsecops.git
cd edxso-devsecops
```

### 2. Start the services

```bash
sudo docker compose up -d --build
```

### 3. Check running services

```bash
sudo docker compose ps
```

### 4. Check API health

```bash
curl http://localhost:5000/health
```

Expected response:

```json
{"status":"healthy"}
```

## Testing

Run credit tests:

```bash
source .venv/bin/activate
python tests/test_credits.py
```

## Monitoring

- Prometheus: http://localhost:9090
- Grafana: http://localhost:3000

## Documentation

See the `docs/` directory for:

- Incident postmortem
- Credit reconciliation report
- Load test results
- Security assessment

## Security

The project uses pip-audit for Python dependency vulnerability scanning and Trivy for container image scanning.

See `docs/security-assessment.md` for findings and limitations.

## Limitations

This is an educational prototype. It uses simulated video generation and Redis-based credit storage. It is not a production billing system.

## Author

Divya Vemulapalli