"""Notifications routes: list and mark notifications as read."""

from flask import Blueprint, jsonify
from flask_jwt_extended import get_jwt_identity, jwt_required

from models import db
from models.models import Notification

notifications_bp = Blueprint("notifications", __name__, url_prefix="/api/notifications")


@notifications_bp.route("", methods=["GET"])
@jwt_required()
def list_notifications():
    current_user_id = int(get_jwt_identity())
    items = (
        Notification.query.filter_by(user_id=current_user_id)
        .order_by(Notification.created_at.desc(), Notification.id.desc())
        .all()
    )
    return jsonify({"notifications": [n.to_dict() for n in items]}), 200


@notifications_bp.route("/<int:notif_id>/read", methods=["POST"])
@jwt_required()
def mark_read(notif_id: int):
    current_user_id = int(get_jwt_identity())
    notif = Notification.query.get_or_404(notif_id)
    if notif.user_id != current_user_id:
        return jsonify({"error": "Unauthorized"}), 403
    notif.is_read = True
    db.session.commit()
    return jsonify({"notification": notif.to_dict()}), 200
