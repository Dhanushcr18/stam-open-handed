"""My Network routes: user search, connection requests, accept/reject/remove."""

from flask import Blueprint, jsonify, request
from flask_jwt_extended import get_jwt_identity, jwt_required
from sqlalchemy import or_

from models import db
from models.models import Connection, Notification, User

network_bp = Blueprint("network", __name__, url_prefix="/api/network")


@network_bp.route("/users", methods=["GET"])
@jwt_required()
def list_users():
    current_user_id = int(get_jwt_identity())
    query = (request.args.get("q") or "").strip().lower()

    users_q = User.query.filter(User.id != current_user_id)
    if query:
        users_q = users_q.filter(User.full_name.ilike(f"%{query}%"))
    users = users_q.all()

    conns = Connection.query.filter(
        or_(
            Connection.requester_id == current_user_id,
            Connection.receiver_id == current_user_id,
        )
    ).all()

    conn_map = {}
    for c in conns:
        other_id = c.receiver_id if c.requester_id == current_user_id else c.requester_id
        conn_map[other_id] = {
            "connection_id": c.id,
            "status": c.status,
            "direction": "outgoing" if c.requester_id == current_user_id else "incoming",
        }

    result = []
    for u in users:
        u_dict = u.to_dict()
        u_dict["connection"] = conn_map.get(u.id)
        result.append(u_dict)

    return jsonify({"users": result}), 200


@network_bp.route("/connections", methods=["GET"])
@jwt_required()
def get_connections():
    current_user_id = int(get_jwt_identity())
    conns = Connection.query.filter(
        or_(
            Connection.requester_id == current_user_id,
            Connection.receiver_id == current_user_id,
        )
    ).all()
    return jsonify({"connections": [c.to_dict() for c in conns]}), 200


@network_bp.route("/request", methods=["POST"])
@jwt_required()
def send_request():
    current_user_id = int(get_jwt_identity())
    actor = User.query.get_or_404(current_user_id)
    data = request.get_json(silent=True) or {}
    receiver_id = data.get("receiver_id")
    if not receiver_id or int(receiver_id) == current_user_id:
        return jsonify({"error": "Invalid receiver_id."}), 400

    receiver_id = int(receiver_id)
    User.query.get_or_404(receiver_id)

    existing = Connection.query.filter(
        or_(
            (Connection.requester_id == current_user_id) & (Connection.receiver_id == receiver_id),
            (Connection.requester_id == receiver_id) & (Connection.receiver_id == current_user_id),
        )
    ).first()
    if existing:
        return jsonify({"connection": existing.to_dict()}), 200

    conn = Connection(requester_id=current_user_id, receiver_id=receiver_id, status="pending")
    db.session.add(conn)
    db.session.add(
        Notification(
            user_id=receiver_id,
            category="connection",
            message=f"{actor.full_name} sent you a connection request.",
        )
    )
    db.session.commit()
    return jsonify({"connection": conn.to_dict()}), 201


@network_bp.route("/respond", methods=["POST"])
@jwt_required()
def respond_request():
    current_user_id = int(get_jwt_identity())
    actor = User.query.get_or_404(current_user_id)
    data = request.get_json(silent=True) or {}
    connection_id = data.get("connection_id")
    action = (data.get("action") or "").strip().lower()

    if action not in ("accept", "reject"):
        return jsonify({"error": "Action must be 'accept' or 'reject'."}), 400

    conn = Connection.query.get_or_404(int(connection_id))
    if conn.receiver_id != current_user_id:
        return jsonify({"error": "Unauthorized to respond to this request."}), 403

    conn.status = "accepted" if action == "accept" else "rejected"
    if action == "accept":
        db.session.add(
            Notification(
                user_id=conn.requester_id,
                category="connection",
                message=f"{actor.full_name} accepted your connection request.",
            )
        )
    db.session.commit()
    return jsonify({"connection": conn.to_dict()}), 200


@network_bp.route("/remove/<int:connection_id>", methods=["DELETE"])
@jwt_required()
def remove_connection(connection_id: int):
    current_user_id = int(get_jwt_identity())
    conn = Connection.query.get_or_404(connection_id)
    if current_user_id not in (conn.requester_id, conn.receiver_id):
        return jsonify({"error": "Unauthorized"}), 403
    db.session.delete(conn)
    db.session.commit()
    return jsonify({"message": "Connection removed."}), 200
