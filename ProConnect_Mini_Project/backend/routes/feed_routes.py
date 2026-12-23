"""Home Feed routes: create/list/delete posts, toggle likes, and add comments."""

from flask import Blueprint, jsonify, request
from flask_jwt_extended import get_jwt_identity, jwt_required

from models import db
from models.models import Comment, Like, Notification, Post, User

feed_bp = Blueprint("feed", __name__, url_prefix="/api/posts")


@feed_bp.route("", methods=["GET"])
@jwt_required()
def list_posts():
    current_user_id = int(get_jwt_identity())
    posts = Post.query.order_by(Post.created_at.desc(), Post.id.desc()).all()
    return jsonify({"posts": [p.to_dict(current_user_id) for p in posts]}), 200


@feed_bp.route("", methods=["POST"])
@jwt_required()
def create_post():
    current_user_id = int(get_jwt_identity())
    data = request.get_json(silent=True) or {}
    content = (data.get("content") or "").strip()
    if not content:
        return jsonify({"error": "Post content cannot be empty."}), 400

    post = Post(user_id=current_user_id, content=content)
    db.session.add(post)
    db.session.commit()
    return jsonify({"post": post.to_dict(current_user_id)}), 201


@feed_bp.route("/<int:post_id>", methods=["DELETE"])
@jwt_required()
def delete_post(post_id: int):
    current_user_id = int(get_jwt_identity())
    current_user = User.query.get_or_404(current_user_id)
    post = Post.query.get_or_404(post_id)

    if post.user_id != current_user_id and current_user.role != "admin":
        return jsonify({"error": "Unauthorized to delete this post."}), 403

    db.session.delete(post)
    db.session.commit()
    return jsonify({"message": "Post deleted."}), 200


@feed_bp.route("/<int:post_id>/like", methods=["POST"])
@jwt_required()
def toggle_like(post_id: int):
    current_user_id = int(get_jwt_identity())
    post = Post.query.get_or_404(post_id)
    actor = User.query.get_or_404(current_user_id)

    existing = Like.query.filter_by(post_id=post.id, user_id=current_user_id).first()
    if existing:
        db.session.delete(existing)
    else:
        db.session.add(Like(post_id=post.id, user_id=current_user_id))
        if post.user_id != current_user_id:
            db.session.add(
                Notification(
                    user_id=post.user_id,
                    category="like",
                    message=f"{actor.full_name} liked your post.",
                )
            )
    db.session.commit()
    return jsonify({"post": post.to_dict(current_user_id)}), 200


@feed_bp.route("/<int:post_id>/comment", methods=["POST"])
@jwt_required()
def add_comment(post_id: int):
    current_user_id = int(get_jwt_identity())
    post = Post.query.get_or_404(post_id)
    actor = User.query.get_or_404(current_user_id)
    data = request.get_json(silent=True) or {}
    content = (data.get("content") or "").strip()
    if not content:
        return jsonify({"error": "Comment cannot be empty."}), 400

    comment = Comment(post_id=post.id, user_id=current_user_id, content=content)
    db.session.add(comment)
    if post.user_id != current_user_id:
        db.session.add(
            Notification(
                user_id=post.user_id,
                category="comment",
                message=f"{actor.full_name} commented on your post.",
            )
        )
    db.session.commit()
    return jsonify({"post": post.to_dict(current_user_id)}), 200
