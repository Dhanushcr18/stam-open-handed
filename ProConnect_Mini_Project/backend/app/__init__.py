"""Flask application factory for ProConnect."""

from flask import Flask, jsonify
from flask_cors import CORS
from flask_jwt_extended import JWTManager

from config import Config, DB_PATH
from database.seed import seed_database
from models import db
from routes.admin_routes import admin_bp
from routes.auth_routes import auth_bp
from routes.feed_routes import feed_bp
from routes.jobs_routes import jobs_bp
from routes.messaging_routes import messaging_bp
from routes.network_routes import network_bp
from routes.notifications_routes import notifications_bp
from routes.profile_routes import profile_bp


def create_app() -> Flask:
    """Create, configure, and initialize the ProConnect Flask application."""
    app = Flask(__name__)
    app.config.from_object(Config)

    DB_PATH.parent.mkdir(parents=True, exist_ok=True)
    CORS(app, resources={r"/api/*": {"origins": "*"}})
    db.init_app(app)
    JWTManager(app)

    app.register_blueprint(auth_bp)
    app.register_blueprint(profile_bp)
    app.register_blueprint(feed_bp)
    app.register_blueprint(network_bp)
    app.register_blueprint(jobs_bp)
    app.register_blueprint(messaging_bp)
    app.register_blueprint(notifications_bp)
    app.register_blueprint(admin_bp)

    @app.route("/api/health", methods=["GET"])
    def health():
        return jsonify({"status": "ok", "service": "ProConnect API"}), 200

    with app.app_context():
        db.create_all()
        seed_database()

    return app
