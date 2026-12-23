"""SQLAlchemy database models for ProConnect."""

from datetime import datetime, timezone
from werkzeug.security import check_password_hash, generate_password_hash

from models import db


def utcnow() -> datetime:
    return datetime.now(timezone.utc)


class User(db.Model):
    __tablename__ = "users"

    id = db.Column(db.Integer, primary_key=True)
    full_name = db.Column(db.String(120), nullable=False)
    email = db.Column(db.String(150), unique=True, nullable=False, index=True)
    password_hash = db.Column(db.String(256), nullable=False)
    role = db.Column(db.String(20), default="member", nullable=False)  # 'member' or 'admin'
    created_at = db.Column(db.DateTime, default=utcnow)

    profile = db.relationship("Profile", backref="user", uselist=False, cascade="all, delete-orphan")
    posts = db.relationship("Post", backref="author", cascade="all, delete-orphan")
    educations = db.relationship("Education", backref="user", cascade="all, delete-orphan")
    experiences = db.relationship("Experience", backref="user", cascade="all, delete-orphan")
    skills = db.relationship("Skill", backref="user", cascade="all, delete-orphan")

    def set_password(self, raw_password: str) -> None:
        self.password_hash = generate_password_hash(raw_password)

    def check_password(self, raw_password: str) -> bool:
        return check_password_hash(self.password_hash, raw_password)

    def to_dict(self) -> dict:
        return {
            "id": self.id,
            "full_name": self.full_name,
            "email": self.email,
            "role": self.role,
            "headline": self.profile.headline if self.profile else "",
            "location": self.profile.location if self.profile else "",
            "avatar_url": self.profile.avatar_url if self.profile else "",
            "created_at": self.created_at.isoformat() if self.created_at else "",
        }


class Profile(db.Model):
    __tablename__ = "profiles"

    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, db.ForeignKey("users.id"), unique=True, nullable=False)
    headline = db.Column(db.String(200), default="Software Professional")
    location = db.Column(db.String(120), default="Bengaluru, India")
    about = db.Column(db.Text, default="")
    avatar_url = db.Column(db.String(300), default="")
    cover_url = db.Column(db.String(300), default="")

    def to_dict(self) -> dict:
        return {
            "id": self.id,
            "user_id": self.user_id,
            "headline": self.headline,
            "location": self.location,
            "about": self.about,
            "avatar_url": self.avatar_url,
            "cover_url": self.cover_url,
        }


class Education(db.Model):
    __tablename__ = "education"

    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, db.ForeignKey("users.id"), nullable=False)
    institution = db.Column(db.String(150), nullable=False)
    degree = db.Column(db.String(120), nullable=False)
    field_of_study = db.Column(db.String(120), default="")
    start_year = db.Column(db.String(10), default="")
    end_year = db.Column(db.String(10), default="")

    def to_dict(self) -> dict:
        return {
            "id": self.id,
            "user_id": self.user_id,
            "institution": self.institution,
            "degree": self.degree,
            "field_of_study": self.field_of_study,
            "start_year": self.start_year,
            "end_year": self.end_year,
        }


class Experience(db.Model):
    __tablename__ = "experience"

    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, db.ForeignKey("users.id"), nullable=False)
    title = db.Column(db.String(120), nullable=False)
    company = db.Column(db.String(120), nullable=False)
    location = db.Column(db.String(120), default="")
    duration = db.Column(db.String(80), default="")
    description = db.Column(db.Text, default="")

    def to_dict(self) -> dict:
        return {
            "id": self.id,
            "user_id": self.user_id,
            "title": self.title,
            "company": self.company,
            "location": self.location,
            "duration": self.duration,
            "description": self.description,
        }


class Skill(db.Model):
    __tablename__ = "skills"

    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, db.ForeignKey("users.id"), nullable=False)
    name = db.Column(db.String(80), nullable=False)

    def to_dict(self) -> dict:
        return {"id": self.id, "user_id": self.user_id, "name": self.name}


class Post(db.Model):
    __tablename__ = "posts"

    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, db.ForeignKey("users.id"), nullable=False)
    content = db.Column(db.Text, nullable=False)
    created_at = db.Column(db.DateTime, default=utcnow)

    comments = db.relationship("Comment", backref="post", cascade="all, delete-orphan")
    likes = db.relationship("Like", backref="post", cascade="all, delete-orphan")

    def to_dict(self, current_user_id: int | None = None) -> dict:
        liked_by_me = any(lk.user_id == current_user_id for lk in self.likes) if current_user_id else False
        return {
            "id": self.id,
            "user_id": self.user_id,
            "author_name": self.author.full_name if self.author else "Member",
            "author_headline": self.author.profile.headline if self.author and self.author.profile else "",
            "content": self.content,
            "likes_count": len(self.likes),
            "liked_by_me": liked_by_me,
            "comments_count": len(self.comments),
            "comments": [c.to_dict() for c in self.comments],
            "created_at": self.created_at.isoformat() if self.created_at else "",
        }


class Comment(db.Model):
    __tablename__ = "comments"

    id = db.Column(db.Integer, primary_key=True)
    post_id = db.Column(db.Integer, db.ForeignKey("posts.id"), nullable=False)
    user_id = db.Column(db.Integer, db.ForeignKey("users.id"), nullable=False)
    content = db.Column(db.Text, nullable=False)
    created_at = db.Column(db.DateTime, default=utcnow)

    author = db.relationship("User")

    def to_dict(self) -> dict:
        return {
            "id": self.id,
            "post_id": self.post_id,
            "user_id": self.user_id,
            "author_name": self.author.full_name if self.author else "Member",
            "content": self.content,
            "created_at": self.created_at.isoformat() if self.created_at else "",
        }


class Like(db.Model):
    __tablename__ = "likes"

    id = db.Column(db.Integer, primary_key=True)
    post_id = db.Column(db.Integer, db.ForeignKey("posts.id"), nullable=False)
    user_id = db.Column(db.Integer, db.ForeignKey("users.id"), nullable=False)
    __table_args__ = (db.UniqueConstraint("post_id", "user_id", name="uq_post_user_like"),)


class Connection(db.Model):
    __tablename__ = "connections"

    id = db.Column(db.Integer, primary_key=True)
    requester_id = db.Column(db.Integer, db.ForeignKey("users.id"), nullable=False)
    receiver_id = db.Column(db.Integer, db.ForeignKey("users.id"), nullable=False)
    status = db.Column(db.String(20), default="pending", nullable=False)  # pending, accepted, rejected
    created_at = db.Column(db.DateTime, default=utcnow)

    requester = db.relationship("User", foreign_keys=[requester_id])
    receiver = db.relationship("User", foreign_keys=[receiver_id])

    def to_dict(self) -> dict:
        return {
            "id": self.id,
            "requester_id": self.requester_id,
            "receiver_id": self.receiver_id,
            "requester_name": self.requester.full_name if self.requester else "",
            "requester_headline": self.requester.profile.headline if self.requester and self.requester.profile else "",
            "receiver_name": self.receiver.full_name if self.receiver else "",
            "receiver_headline": self.receiver.profile.headline if self.receiver and self.receiver.profile else "",
            "status": self.status,
            "created_at": self.created_at.isoformat() if self.created_at else "",
        }


class Job(db.Model):
    __tablename__ = "jobs"

    id = db.Column(db.Integer, primary_key=True)
    posted_by = db.Column(db.Integer, db.ForeignKey("users.id"), nullable=False)
    title = db.Column(db.String(150), nullable=False)
    company = db.Column(db.String(150), nullable=False)
    location = db.Column(db.String(120), nullable=False)
    job_type = db.Column(db.String(60), default="Full-time")
    description = db.Column(db.Text, nullable=False)
    created_at = db.Column(db.DateTime, default=utcnow)

    applications = db.relationship("JobApplication", backref="job", cascade="all, delete-orphan")

    def to_dict(self, current_user_id: int | None = None) -> dict:
        app_status = None
        if current_user_id:
            for app in self.applications:
                if app.user_id == current_user_id:
                    app_status = app.status
                    break
        return {
            "id": self.id,
            "posted_by": self.posted_by,
            "title": self.title,
            "company": self.company,
            "location": self.location,
            "job_type": self.job_type,
            "description": self.description,
            "applied": app_status is not None,
            "application_status": app_status,
            "created_at": self.created_at.isoformat() if self.created_at else "",
        }


class JobApplication(db.Model):
    __tablename__ = "job_applications"

    id = db.Column(db.Integer, primary_key=True)
    job_id = db.Column(db.Integer, db.ForeignKey("jobs.id"), nullable=False)
    user_id = db.Column(db.Integer, db.ForeignKey("users.id"), nullable=False)
    status = db.Column(db.String(40), default="Applied", nullable=False)
    applied_at = db.Column(db.DateTime, default=utcnow)

    __table_args__ = (db.UniqueConstraint("job_id", "user_id", name="uq_job_user_app"),)

    def to_dict(self) -> dict:
        return {
            "id": self.id,
            "job_id": self.job_id,
            "job_title": self.job.title if self.job else "",
            "company": self.job.company if self.job else "",
            "user_id": self.user_id,
            "status": self.status,
            "applied_at": self.applied_at.isoformat() if self.applied_at else "",
        }


class Message(db.Model):
    __tablename__ = "messages"

    id = db.Column(db.Integer, primary_key=True)
    sender_id = db.Column(db.Integer, db.ForeignKey("users.id"), nullable=False)
    receiver_id = db.Column(db.Integer, db.ForeignKey("users.id"), nullable=False)
    content = db.Column(db.Text, nullable=False)
    created_at = db.Column(db.DateTime, default=utcnow)

    sender = db.relationship("User", foreign_keys=[sender_id])
    receiver = db.relationship("User", foreign_keys=[receiver_id])

    def to_dict(self) -> dict:
        return {
            "id": self.id,
            "sender_id": self.sender_id,
            "receiver_id": self.receiver_id,
            "sender_name": self.sender.full_name if self.sender else "",
            "receiver_name": self.receiver.full_name if self.receiver else "",
            "content": self.content,
            "created_at": self.created_at.isoformat() if self.created_at else "",
        }


class Notification(db.Model):
    __tablename__ = "notifications"

    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, db.ForeignKey("users.id"), nullable=False)
    category = db.Column(db.String(40), nullable=False)  # connection, like, comment, job
    message = db.Column(db.String(300), nullable=False)
    is_read = db.Column(db.Boolean, default=False)
    created_at = db.Column(db.DateTime, default=utcnow)

    def to_dict(self) -> dict:
        return {
            "id": self.id,
            "user_id": self.user_id,
            "category": self.category,
            "message": self.message,
            "is_read": self.is_read,
            "created_at": self.created_at.isoformat() if self.created_at else "",
        }
