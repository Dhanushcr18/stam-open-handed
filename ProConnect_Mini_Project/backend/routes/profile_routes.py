"""Profile routes: view profile, edit profile, and manage skills/education/experience."""

from flask import Blueprint, jsonify, request
from flask_jwt_extended import get_jwt_identity, jwt_required

from models import db
from models.models import Education, Experience, Profile, Skill, User

profile_bp = Blueprint("profiles", __name__, url_prefix="/api/profiles")


def _build_full_profile(user: User) -> dict:
    profile = user.profile
    return {
        "user": user.to_dict(),
        "profile": profile.to_dict() if profile else {},
        "education": [e.to_dict() for e in user.educations],
        "experience": [ex.to_dict() for ex in user.experiences],
        "skills": [s.to_dict() for s in user.skills],
    }


@profile_bp.route("/<int:user_id>", methods=["GET"])
@jwt_required()
def get_profile(user_id: int):
    user = User.query.get_or_404(user_id)
    return jsonify(_build_full_profile(user)), 200


@profile_bp.route("/<int:user_id>", methods=["PUT"])
@jwt_required()
def update_profile(user_id: int):
    current_user_id = int(get_jwt_identity())
    if current_user_id != user_id:
        return jsonify({"error": "Unauthorized: you can only edit your own profile."}), 403

    user = User.query.get_or_404(user_id)
    data = request.get_json(silent=True) or {}

    if "full_name" in data and data["full_name"].strip():
        user.full_name = data["full_name"].strip()

    profile = user.profile or Profile(user_id=user.id)
    for field in ("headline", "location", "about", "avatar_url", "cover_url"):
        if field in data and data[field] is not None:
            setattr(profile, field, str(data[field]).strip())

    db.session.add(profile)
    db.session.commit()
    return jsonify(_build_full_profile(user)), 200


@profile_bp.route("/skills", methods=["POST"])
@jwt_required()
def add_skill():
    current_user_id = int(get_jwt_identity())
    data = request.get_json(silent=True) or {}
    name = (data.get("name") or "").strip()
    if not name:
        return jsonify({"error": "Skill name is required."}), 400

    existing = Skill.query.filter_by(user_id=current_user_id, name=name).first()
    if existing:
        return jsonify({"skill": existing.to_dict()}), 200

    skill = Skill(user_id=current_user_id, name=name)
    db.session.add(skill)
    db.session.commit()
    return jsonify({"skill": skill.to_dict()}), 201


@profile_bp.route("/skills/<int:skill_id>", methods=["DELETE"])
@jwt_required()
def delete_skill(skill_id: int):
    current_user_id = int(get_jwt_identity())
    skill = Skill.query.get_or_404(skill_id)
    if skill.user_id != current_user_id:
        return jsonify({"error": "Unauthorized"}), 403
    db.session.delete(skill)
    db.session.commit()
    return jsonify({"message": "Skill removed"}), 200


@profile_bp.route("/education", methods=["POST"])
@jwt_required()
def add_education():
    current_user_id = int(get_jwt_identity())
    data = request.get_json(silent=True) or {}
    institution = (data.get("institution") or "").strip()
    degree = (data.get("degree") or "").strip()
    if not institution or not degree:
        return jsonify({"error": "Institution and degree are required."}), 400
    edu = Education(
        user_id=current_user_id,
        institution=institution,
        degree=degree,
        field_of_study=(data.get("field_of_study") or "").strip(),
        start_year=(data.get("start_year") or "").strip(),
        end_year=(data.get("end_year") or "").strip(),
    )
    db.session.add(edu)
    db.session.commit()
    return jsonify({"education": edu.to_dict()}), 201


@profile_bp.route("/experience", methods=["POST"])
@jwt_required()
def add_experience():
    current_user_id = int(get_jwt_identity())
    data = request.get_json(silent=True) or {}
    title = (data.get("title") or "").strip()
    company = (data.get("company") or "").strip()
    if not title or not company:
        return jsonify({"error": "Job title and company are required."}), 400
    exp = Experience(
        user_id=current_user_id,
        title=title,
        company=company,
        location=(data.get("location") or "").strip(),
        duration=(data.get("duration") or "").strip(),
        description=(data.get("description") or "").strip(),
    )
    db.session.add(exp)
    db.session.commit()
    return jsonify({"experience": exp.to_dict()}), 201
