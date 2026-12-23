"""Messaging routes: list conversation partners, view messages, send message."""

from flask import Blueprint, jsonify, request
from flask_jwt_extended import get_jwt_identity, jwt_required
from sqlalchemy import and_, or_

from models import db
from models.models import Message, User

messaging_bp = Blueprint("messaging", __name__, url_prefix="/api/messages")


@messaging_bp.route("/conversations", methods=["GET"])
@jwt_required()
def list_conversations():
    current_user_id = int(get_jwt_identity())
    peers = User.query.filter(User.id != current_user_id).all()
    return jsonify({"users": [u.to_dict() for u in peers]}), 200


@messaging_bp.route("/<int:peer_id>", methods=["GET"])
@jwt_required()
def get_messages(peer_id: int):
    current_user_id = int(get_jwt_identity())
    msgs = (
        Message.query.filter(
            or_(
                and_(Message.sender_id == current_user_id, Message.receiver_id == peer_id),
                and_(Message.sender_id == peer_id, Message.receiver_id == current_user_id),
            )
        )
        .order_by(Message.created_at.asc(), Message.id.asc())
        .all()
    )
    return jsonify({"messages": [m.to_dict() for m in msgs]}), 200


@messaging_bp.route("", methods=["POST"])
@jwt_required()
def send_message():
    current_user_id = int(get_jwt_identity())
    data = request.get_json(silent=True) or {}
    receiver_id = data.get("receiver_id")
    content = (data.get("content") or "").strip()

    if not receiver_id or not content:
        return jsonify({"error": "Receiver and message content are required."}), 400

    User.query.get_or_404(int(receiver_id))
    msg = Message(sender_id=current_user_id, receiver_id=int(receiver_id), content=content)
    db.session.add(msg)
    db.session.commit()
    return jsonify({"message": msg.to_dict()}), 201
