
import redis
from config import Config

redis_connection = redis.from_url(
    Config.REDIS_URL,
    decode_responses=True
)

CREDITS_PER_VIDEO = 10


def reserve_credits(user_id, job_id):
    account_key = f"user:{user_id}"
    reservation_key = f"reservation:{job_id}"

    script = """
    if redis.call("EXISTS", KEYS[2]) == 1 then
        return "already_reserved"
    end

    local available = tonumber(
        redis.call("HGET", KEYS[1], "available") or "0"
    )

    local amount = tonumber(ARGV[2])

    if available < amount then
        return "insufficient_credits"
    end

    redis.call("HINCRBY", KEYS[1], "available", -amount)
    redis.call("HINCRBY", KEYS[1], "reserved", amount)

    redis.call("HSET", KEYS[2],
        "user_id", ARGV[1],
        "amount", amount,
        "status", "reserved"
    )

    return "reserved"
    """

    return redis_connection.eval(
        script,
        2,
        account_key,
        reservation_key,
        user_id,
        CREDITS_PER_VIDEO
    )


def confirm_credits(job_id):
    reservation_key = f"reservation:{job_id}"

    script = """
    local status = redis.call("HGET", KEYS[1], "status")

    if status == "confirmed" then
        return "already_confirmed"
    end

    if status ~= "reserved" then
        return "reservation_not_found"
    end

    local user_id = redis.call("HGET", KEYS[1], "user_id")
    local amount = tonumber(redis.call("HGET", KEYS[1], "amount"))
    local account_key = "user:" .. user_id

    redis.call("HINCRBY", account_key, "reserved", -amount)
    redis.call("HINCRBY", account_key, "spent", amount)
    redis.call("HSET", KEYS[1], "status", "confirmed")

    return "confirmed"
    """

    return redis_connection.eval(
        script,
        1,
        reservation_key
    )


def release_credits(job_id):
    reservation_key = f"reservation:{job_id}"

    script = """
    local status = redis.call("HGET", KEYS[1], "status")

    if status == "released" then
        return "already_released"
    end

    if status ~= "reserved" then
        return "reservation_not_found"
    end

    local user_id = redis.call("HGET", KEYS[1], "user_id")
    local amount = tonumber(redis.call("HGET", KEYS[1], "amount"))
    local account_key = "user:" .. user_id

    redis.call("HINCRBY", account_key, "reserved", -amount)
    redis.call("HINCRBY", account_key, "available", amount)
    redis.call("HSET", KEYS[1], "status", "released")

    return "released"
    """

    return redis_connection.eval(
        script,
        1,
        reservation_key
    )


def get_credit_balance(user_id):
    account_key = f"user:{user_id}"

    balance = redis_connection.hgetall(account_key)

    return {
        "available": int(balance.get("available", 0)),
        "reserved": int(balance.get("reserved", 0)),
        "spent": int(balance.get("spent", 0))
    }
