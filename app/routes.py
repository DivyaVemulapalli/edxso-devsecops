
import uuid

from rq import Retry
from flask import Blueprint, jsonify, request
from rq.job import Job

from app.jobs import (
    job_queue,
    generate_video,
    on_video_success,
    on_video_failure
)

from app.credits import (
    reserve_credits,
    release_credits,
    get_credit_balance
)

main = Blueprint("main", __name__)

DEMO_USER_ID = "demo-user-1"


@main.route("/health", methods=["GET"])
def health():
    return jsonify({"status": "healthy"})


@main.route("/api/generate", methods=["POST"])
def generate():
    data = request.get_json(silent=True) or {}
    prompt = data.get("prompt")

    if not isinstance(prompt, str) or not prompt.strip():
        return jsonify({"error": "Prompt is required"}), 400

    job_id = str(uuid.uuid4())

    # Reserve credits before adding the job to the queue.
    reservation = reserve_credits(DEMO_USER_ID, job_id)

    if reservation == "insufficient_credits":
        return jsonify({
            "error": "Insufficient credits"
        }), 402

    if reservation != "reserved":
        return jsonify({
            "error": "Could not reserve credits",
            "details": reservation
        }), 409

    try:
        job = job_queue.enqueue_call(
            func=generate_video,
            args=(prompt.strip(),),
            job_id=job_id,
            retry=Retry(max=2, interval=[10, 20]),
            on_success=on_video_success,
            on_failure=on_video_failure
        )

    except Exception:
        # Return reserved credits if enqueueing fails.
        release_credits(job_id)

        return jsonify({
            "error": "Could not add job to the queue"
        }), 503

    return jsonify({
        "message": "Video generation started",
        "job_id": job.id,
        "status": "queued",
        "credits_reserved": 10
    }), 202


@main.route("/api/jobs/<job_id>", methods=["GET"])
def get_job_status(job_id):
    try:
        job = Job.fetch(job_id, connection=job_queue.connection)

        return jsonify({
            "job_id": job.id,
            "status": job.get_status(),
            "result": job.result
        })

    except Exception:
        return jsonify({
            "error": "Job not found"
        }), 404
@main.route("/api/credits/<user_id>", methods=["GET"])
def get_user_credits(user_id):
    balance = get_credit_balance(user_id)

    return jsonify(balance)
