# Incident Postmortem: Video Generation Job Failure

## 1. Incident Summary

A simulated video generation failure occurred during background
job processing. The failure was triggered using the test prompt
`FAIL_TEST`.

The incident was used to verify job retry behavior and ensure
that users were not charged for unsuccessful video generation.

## 2. Impact

- The affected video generation job did not complete.
- The job was retried according to the configured retry policy.
- No permanent credit deduction should occur for the failed job.
- Other queued jobs were not intentionally affected by this test.

## 3. Root Cause

The application deliberately raised an exception when the
prompt was `FAIL_TEST`.

This simulated a video generation processing failure and
allowed the retry and credit reconciliation mechanisms to
be tested.

## 4. Detection

The failure was identified through the RQ worker logs and
the final job status returned by the job status endpoint.

## 5. Resolution

The application uses the following recovery mechanisms:

- RQ retries failed jobs up to two times.
- Successful jobs confirm the reserved credit amount.
- Jobs that finally fail release their reserved credits.
- Redis Lua scripts perform atomic credit balance updates.
- Duplicate confirmation and release operations are prevented.

## 6. Preventive Measures

- Keep retry limits configurable.
- Monitor worker failures and queue health.
- Monitor available, reserved, and spent credit balances.
- Test successful jobs, failed jobs, and duplicate callbacks.
- Maintain logs for job processing and credit reconciliation.

## 7. Lessons Learned

Background job failures must not result in incorrect user
billing. Credit reservation and reconciliation should be
idempotent and atomic to prevent duplicate deductions or
refunds.

## 8. Scope and Limitations

This was a controlled failure simulation in a development
environment. It was not a real production outage.

Credit records are maintained in Redis for this prototype.
A production system would require durable transaction records,
authentication, access controls, and additional reconciliation
monitoring.