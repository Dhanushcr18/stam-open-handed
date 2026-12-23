"""Admin Dashboard routes: platform statistics and user/post/job management."""

from flask import Blueprint, jsonify
from flask_jwt_extended import get_jwt_identity, jwt_required

from models import db
from models.models import Job, Post, User

admin_bp = Blueprint("admin", __name__, url_prefix="/api/admin")


def _require_admin() -> User | None:
    user_id = int(get_jwt_identity())
    user = User.query.get(user_id)
    if not user or user.role != "admin":
        return None
    return user


@admin_bp.route("/stats", methods=["GET"])
@jwt_required()
def stats():
    if not _require_admin():
        return jsonify({"error": "Admin access required."}), 403
    return jsonify(
        {
            "total_users": User.query.count(),
            "total_posts": Post.query.count(),
            "total_jobs": Job.query.count(),
            "users": [u.to_dict() for u in User.query.order_by(User.id.asc()).all()],
            "posts": [p.to_dict() for p in Post.query.order_by(Post.id.desc()).all()],
            "jobs": [j.to_dict() for j in Job.query.order_by(Job.id.desc()).all()],
        }
    ), 200


@admin_bp.route("/users/<int:user_id>", methods=["DELETE"])
@jwt_required()
def delete_user(user_id: int):
    admin = _require_admin()
    if not admin:
        return jsonify({"error": "Admin access required."}), 403
    if admin.id == user_id:
        return jsonify({"error": "Cannot delete your own admin account."}), 400
    user = User.query.get_or_404(user_id)
    db.session.delete(user)
    db.session.commit()
    return jsonify({"message": "User deleted."}), 200


@admin_bp.route("/jobs/<int:job_id>", methods=["DELETE"])
@jwt_required()
def delete_job(job_id: int):
    if not _require_admin():
        return jsonify({"error": "Admin access required."}), 403
    job = Job.query.get_or_404(job_id)
    db.session.delete(job)
    db.session.commit()
    return jsonify({"message": "Job deleted."}), 200
