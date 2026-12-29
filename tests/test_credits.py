import sys
import os

sys.path.insert(
    0,
    os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
)
from app.credits import (
    redis_connection,
    reserve_credits,
    confirm_credits,
    release_credits,
    get_credit_balance
)


# Create separate test accounts
confirm_user = "credit-confirm-test"
release_user = "credit-release-test"

confirm_job = "test-confirm-job-001"
release_job = "test-release-job-001"

# Reset only our dedicated test data
redis_connection.delete(
    f"user:{confirm_user}",
    f"user:{release_user}",
    f"reservation:{confirm_job}",
    f"reservation:{release_job}"
)

redis_connection.hset(
    f"user:{confirm_user}",
    mapping={"available": 100, "reserved": 0, "spent": 0}
)

redis_connection.hset(
    f"user:{release_user}",
    mapping={"available": 100, "reserved": 0, "spent": 0}
)


# TEST 1: Credit reservation
print("\nTEST 1: Credit reservation")

result = reserve_credits(confirm_user, confirm_job)
print("Reservation:", result)

print("Balance:", get_credit_balance(confirm_user))

assert result == "reserved"

# Duplicate reservation protection
result = reserve_credits(confirm_user, confirm_job)
print("Duplicate reservation:", result)

assert result == "already_reserved"


# TEST 2: Credit confirmation
print("\nTEST 2: Credit confirmation")

result = confirm_credits(confirm_job)
print("Confirmation:", result)

print("Balance:", get_credit_balance(confirm_user))

assert result == "confirmed"

# Duplicate confirmation protection
result = confirm_credits(confirm_job)
print("Duplicate confirmation:", result)

assert result == "already_confirmed"


# TEST 3: Credit release
print("\nTEST 3: Credit release")

result = reserve_credits(release_user, release_job)
print("Reservation:", result)

result = release_credits(release_job)
print("Release:", result)

print("Balance:", get_credit_balance(release_user))

assert result == "released"

# Duplicate release protection
result = release_credits(release_job)
print("Duplicate release:", result)

assert result == "already_released"


# TEST 4: Insufficient credits
print("\nTEST 4: Insufficient credits")

result = reserve_credits(
    "credit-confirm-test",
    "test-job-insufficient"
)

# This account has 90 available credits, so this reservation
# should succeed. We test insufficient credits separately below.

redis_connection.hset(
    "user:credit-insufficient-test",
    mapping={"available": 5, "reserved": 0, "spent": 0}
)

result = reserve_credits(
    "credit-insufficient-test",
    "test-job-insufficient-001"
)

print("Insufficient balance result:", result)

assert result == "insufficient_credits"

print("\nALL CREDIT TESTS PASSED!")
