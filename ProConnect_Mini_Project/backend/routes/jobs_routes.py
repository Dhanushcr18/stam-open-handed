"""Jobs routes: search jobs, post jobs, apply for jobs, and view application status."""

from flask import Blueprint, jsonify, request
from flask_jwt_extended import get_jwt_identity, jwt_required

from models import db
from models.models import Job, JobApplication, Notification, User

jobs_bp = Blueprint("jobs", __name__, url_prefix="/api/jobs")


@jobs_bp.route("", methods=["GET"])
@jwt_required()
def list_jobs():
    current_user_id = int(get_jwt_identity())
    title_q = (request.args.get("title") or "").strip()
    location_q = (request.args.get("location") or "").strip()

    q = Job.query
    if title_q:
        q = q.filter(Job.title.ilike(f"%{title_q}%"))
    if location_q:
        q = q.filter(Job.location.ilike(f"%{location_q}%"))

    jobs = q.order_by(Job.created_at.desc(), Job.id.desc()).all()
    return jsonify({"jobs": [j.to_dict(current_user_id) for j in jobs]}), 200


@jobs_bp.route("", methods=["POST"])
@jwt_required()
def create_job():
    current_user_id = int(get_jwt_identity())
    data = request.get_json(silent=True) or {}
    title = (data.get("title") or "").strip()
    company = (data.get("company") or "").strip()
    location = (data.get("location") or "").strip()
    job_type = (data.get("job_type") or "Full-time").strip()
    description = (data.get("description") or "").strip()

    if not title or not company or not location or not description:
        return jsonify({"error": "Title, company, location, and description are required."}), 400

    job = Job(
        posted_by=current_user_id,
        title=title,
        company=company,
        location=location,
        job_type=job_type,
        description=description,
    )
    db.session.add(job)
    db.session.commit()
    return jsonify({"job": job.to_dict(current_user_id)}), 201


@jobs_bp.route("/<int:job_id>/apply", methods=["POST"])
@jwt_required()
def apply_job(job_id: int):
    current_user_id = int(get_jwt_identity())
    job = Job.query.get_or_404(job_id)
    applicant = User.query.get_or_404(current_user_id)

    existing = JobApplication.query.filter_by(job_id=job.id, user_id=current_user_id).first()
    if existing:
        return jsonify({"error": "You have already applied for this job."}), 409

    application = JobApplication(job_id=job.id, user_id=current_user_id, status="Applied")
    db.session.add(application)
    db.session.add(
        Notification(
            user_id=current_user_id,
            category="job",
            message=f"Application submitted for {job.title} at {job.company}.",
        )
    )
    if job.posted_by != current_user_id:
        db.session.add(
            Notification(
                user_id=job.posted_by,
                category="job",
                message=f"{applicant.full_name} applied for {job.title}.",
            )
        )
    db.session.commit()
    return jsonify({"application": application.to_dict(), "job": job.to_dict(current_user_id)}), 201


@jobs_bp.route("/applications", methods=["GET"])
@jwt_required()
def my_applications():
    current_user_id = int(get_jwt_identity())
    apps = JobApplication.query.filter_by(user_id=current_user_id).order_by(JobApplication.applied_at.desc()).all()
    return jsonify({"applications": [a.to_dict() for a in apps]}), 200
