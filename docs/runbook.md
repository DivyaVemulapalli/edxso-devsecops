# Deployment and Operations Runbook

## 1. Prerequisites

- Docker Engine
- Docker Compose
- Git
- Linux or WSL2 environment

## 2. Start the Application

Navigate to the project directory:

```bash
cd edxso-devsecops
```

Build and start all services:

```bash
sudo docker compose up -d --build
```

## 3. Verify Services

Check service status:

```bash
sudo docker compose ps
```

View service logs:

```bash
sudo docker compose logs -f api
sudo docker compose logs -f worker
sudo docker compose logs -f redis
```

## 4. Health Check

Run:

```bash
curl http://localhost:5000/health
```

Expected response:

```json
{"status":"healthy"}
```

## 5. Submit a Video Generation Job

Run:

```bash
curl -X POST http://localhost:5000/api/generate \
-H "Content-Type: application/json" \
-d '{"prompt":"Test video generation"}'
```

The API returns a job ID and queued status.

## 6. Check Job Status

Replace JOB_ID with the returned job ID:

```bash
curl http://localhost:5000/api/jobs/JOB_ID
```

## 7. Check Credit Balance

```bash
curl http://localhost:5000/api/credits/demo-user-1
```

## 8. Monitoring

- Prometheus: http://localhost:9090
- Grafana: http://localhost:3000

Check Prometheus targets and Grafana dashboards for application metrics.

## 9. Troubleshooting

### API is unavailable

```bash
sudo docker compose logs api
sudo docker compose ps
```

### Worker is not processing jobs

```bash
sudo docker compose logs worker
```

### Redis connection problems

```bash
sudo docker compose logs redis
```

### Restart services

```bash
sudo docker compose restart
```

## 10. Stop the Application

```bash
sudo docker compose down
```

**Important:** Do not use `docker compose down -v` unless you intentionally want to delete persistent volumes and their stored data.

## 11. Security Checks

Run dependency scanning:

```bash
pip-audit
```

Run the credit tests:

```bash
python tests/test_credits.py
```

Review `security-assessment.md` for the container scan findings and known limitations.