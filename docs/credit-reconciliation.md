# Credit Reconciliation Report

## 1. Purpose

This report explains how user credits are handled during
video generation jobs, including successful jobs, failed jobs,
and duplicate processing attempts.

## 2. Credit Configuration

- Credits per video: 10
- Initial demo user balance: 100 credits
- Storage: Redis
- Reservation mechanism: Atomic Redis Lua scripts

## 3. Successful Job

When a video generation request is submitted:

1. Ten credits are moved from available to reserved.
2. The background job is processed.
3. On successful completion, reserved credits move to spent.
4. Duplicate confirmation is prevented.

Expected balance:

| Balance | Credits |
|---|---:|
| Available | 90 |
| Reserved | 0 |
| Spent | 10 |

## 4. Failed Job

When a job finally fails:

1. Reserved credits are released.
2. Ten credits return to available.
3. Reserved credits decrease to zero.
4. Duplicate refunds are prevented.

Expected balance:

| Balance | Credits |
|---|---:|
| Available | 100 |
| Reserved | 0 |
| Spent | 0 |

## 5. Duplicate Processing Protection

Redis Lua scripts check the reservation status before
confirming or releasing credits.

This prevents:
- Duplicate credit deductions.
- Duplicate refunds.
- Invalid reservation state transitions.

## 6. Insufficient Credits

If the available balance is below 10 credits, the
application rejects the request without creating a job.

## 7. Test Evidence

The credit tests verified:

- Successful reservation.
- Duplicate reservation prevention.
- Successful confirmation.
- Duplicate confirmation prevention.
- Failed-job credit release.
- Duplicate release prevention.
- Insufficient balance rejection.

Test result: ALL CREDIT TESTS PASSED!

## 8. Limitations

The current implementation uses Redis as the credit store.
A production implementation should use durable financial
records, transaction auditing, and periodic reconciliation.