
import time
import redis
from rq import Queue
from config import Config
from app.credits import confirm_credits, release_credits

redis_connection = redis.from_url(Config.REDIS_URL)

job_queue = Queue(
    "video_generation",
    connection=redis_connection,
    default_timeout=120
)


def generate_video(prompt):
    print(f"Starting video generation: {prompt}")

    if prompt == "FAIL_TEST":
        raise Exception("Simulated video generation failure")

    time.sleep(30)

    print("Video generation completed successfully.")

    return {
        "status": "completed",
        "prompt": prompt
    }


# Called by RQ after a job succeeds.
def on_video_success(job, connection, result):
    credit_result = confirm_credits(job.id)
    print(f"Credit confirmation for {job.id}: {credit_result}")


# Called by RQ after a job finally fails.
def on_video_failure(job, connection, exc_type, exc_value, traceback):
    credit_result = release_credits(job.id)
    print(f"Credit release for {job.id}: {credit_result}")
