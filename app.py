from flask import Flask, request, jsonify
from flask_cors import CORS
from flask_sqlalchemy import SQLAlchemy
from datetime import datetime
import time
import requests
import os
from dotenv import load_dotenv

# Load .env variables
load_dotenv()

app = Flask(__name__)
CORS(app)

# Database setup
BASE_DIR = os.path.abspath(os.path.dirname(__file__))
DB_PATH = os.path.join(BASE_DIR, "..", "database", "jobs.db")

app.config['SQLALCHEMY_DATABASE_URI'] = f"sqlite:///{DB_PATH}"
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

db = SQLAlchemy(app)

# ------------------ MODEL ------------------
class Job(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    taskName = db.Column(db.String(100), nullable=False)
    payload = db.Column(db.Text, nullable=False)
    priority = db.Column(db.String(20), nullable=False)
    status = db.Column(db.String(20), default="pending")
    createdAt = db.Column(db.DateTime, default=datetime.utcnow)

# Create tables
with app.app_context():
    db.create_all()
    print("Database created!")

# ------------------ ROUTES ------------------

# Create Job
@app.route("/jobs", methods=["POST"])
def create_job():
    data = request.json

    if not data or "taskName" not in data or "payload" not in data or "priority" not in data:
        return jsonify({"error": "Invalid input"}), 400

    job = Job(
        taskName=data["taskName"],
        payload=str(data["payload"]),
        priority=data["priority"]
    )

    db.session.add(job)
    db.session.commit()

    return jsonify({"message": "Job created", "id": job.id}), 201


# List Jobs (with filters)
@app.route("/jobs", methods=["GET"])
def list_jobs():
    status = request.args.get("status")
    priority = request.args.get("priority")

    query = Job.query
    if status:
        query = query.filter_by(status=status)
    if priority:
        query = query.filter_by(priority=priority)

    jobs = query.all()

    return jsonify([
        {
            "id": j.id,
            "taskName": j.taskName,
            "priority": j.priority,
            "status": j.status,
            "createdAt": j.createdAt.isoformat()
        }
        for j in jobs
    ])


# Get single job
@app.route("/jobs/<int:id>", methods=["GET"])
def get_job(id):
    job = Job.query.get_or_404(id)
    return jsonify({
        "id": job.id,
        "taskName": job.taskName,
        "payload": job.payload,
        "priority": job.priority,
        "status": job.status
    })


# Run Job
@app.route("/run-job/<int:id>", methods=["POST"])
def run_job(id):
    job = Job.query.get_or_404(id)

    if job.status != "pending":
        return jsonify({"error": "Job already processed"}), 400

    # Mark running
    job.status = "running"
    db.session.commit()

    # Simulate work
    time.sleep(3)

    # Mark completed
    job.status = "completed"
    db.session.commit()

    # Send webhook
    webhook_url = os.getenv("WEBHOOK_URL")
    if webhook_url:
        try:
            requests.post(webhook_url, json={
                "jobId": job.id,
                "taskName": job.taskName,
                "priority": job.priority,
                "payload": job.payload,
                "completedAt": datetime.utcnow().isoformat()
            })
        except Exception as e:
            print("Webhook failed:", e)

    return jsonify({"message": "Job completed"})


if __name__ == "__main__":
    app.run(debug=True, port=5000)
