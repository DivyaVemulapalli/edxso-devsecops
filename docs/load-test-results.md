# Load Testing Results

## Test Configuration
- Tool: Locust 2.49.0
- Concurrent users: 50
- Ramp-up rate: 5 users/second
- Target: Local Flask API
- Endpoints: `/health`, `/api/credits/demo-user-1`

## Results

| Metric | Result |
|---|---:|
| Total requests | 4,003 |
| Failed requests | 0 |
| Average response time | 6.78 ms |
| Median response time | 7 ms |
| P95 response time | 10 ms |
| P99 response time | 15 ms |
| Maximum response time | 136 ms |
| Throughput | 24.4 requests/sec |

## Conclusion

The application successfully handled 50 concurrent simulated users during the local load test. No request failures were recorded. The average response time was 6.78 ms.

These results represent a local development environment and should not be interpreted as production capacity measurements.