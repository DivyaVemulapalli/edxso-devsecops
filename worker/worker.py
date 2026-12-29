import sys
import os

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import redis
from rq import Worker, Queue
from config import Config

redis_connection = redis.from_url(Config.REDIS_URL)

job_queue = Queue(
    "video_generation",
    connection=redis_connection
)

worker = Worker(
    [job_queue],
    connection=redis_connection
)

if __name__ == "__main__":
    worker.work(with_scheduler=True)