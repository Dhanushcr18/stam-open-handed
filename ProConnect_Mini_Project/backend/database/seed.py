"""Database initialization and realistic seed data for ProConnect."""

from models import db
from models.models import (
    Comment,
    Connection,
    Education,
    Experience,
    Job,
    Like,
    Message,
    Notification,
    Post,
    Profile,
    Skill,
    User,
)


def seed_database() -> None:
    """Populate SQLite with initial users, profiles, posts, jobs, and connections if empty."""
    if User.query.first() is not None:
        return

    # 1. Seed Users (including dedicated Selenium test users & Admin)
    admin = User(full_name="ProConnect Admin", email="admin@proconnect.local", role="admin")
    admin.set_password("Admin@123")

    aarav = User(full_name="Aarav Sharma", email="aarav@proconnect.local", role="member")
    aarav.set_password("Test@1234")

    priya = User(full_name="Priya Nair", email="priya@proconnect.local", role="member")
    priya.set_password("Test@1234")

    rohan = User(full_name="Rohan Verma", email="rohan@proconnect.local", role="member")
    rohan.set_password("Test@1234")

    sneha = User(full_name="Sneha Kulkarni", email="sneha@proconnect.local", role="member")
    sneha.set_password("Test@1234")

    db.session.add_all([admin, aarav, priya, rohan, sneha])
    db.session.flush()

    # 2. Profiles
    profiles = [
        Profile(
            user_id=admin.id,
            headline="Platform Administrator at ProConnect",
            location="Bengaluru, India",
            about="Managing platform operations, moderation, and job board quality.",
        ),
        Profile(
            user_id=aarav.id,
            headline="Senior Python & Automation Engineer",
            location="Bengaluru, India",
            about="Building scalable Python APIs, Selenium test frameworks, and cloud-native web apps.",
        ),
        Profile(
            user_id=priya.id,
            headline="Full-Stack React & Flask Developer",
            location="Hyderabad, India",
            about="Passionate about clean UI/UX, React, Tailwind CSS, and RESTful microservices.",
        ),
        Profile(
            user_id=rohan.id,
            headline="Data Analyst & ML Enthusiast",
            location="Pune, India",
            about="Turning messy datasets into actionable business insights with Python and SQL.",
        ),
        Profile(
            user_id=sneha.id,
            headline="Technical Recruiter at CloudNova",
            location="Bengaluru, India",
            about="Hiring talented software engineers, QA automation specialists, and data analysts.",
        ),
    ]
    db.session.add_all(profiles)

    # 3. Education, Experience & Skills
    db.session.add_all(
        [
            Education(
                user_id=aarav.id,
                institution="BMS College of Engineering",
                degree="B.E.",
                field_of_study="Computer Science",
                start_year="2019",
                end_year="2023",
            ),
            Experience(
                user_id=aarav.id,
                title="Software Engineer",
                company="TechSphere India",
                location="Bengaluru",
                duration="2023 - Present",
                description="Developing Python backend services and automated UI regression suites.",
            ),
            Skill(user_id=aarav.id, name="Python"),
            Skill(user_id=aarav.id, name="Selenium WebDriver"),
            Skill(user_id=aarav.id, name="Flask"),
            Skill(user_id=priya.id, name="React.js"),
            Skill(user_id=priya.id, name="Tailwind CSS"),
        ]
    )

    # 4. Posts, Likes, Comments
    p1 = Post(
        user_id=aarav.id,
        content="Excited to share that our team just launched a new Python + React microservice architecture! #Python #WebDev",
    )
    p2 = Post(
        user_id=priya.id,
        content="Clean component design with Tailwind CSS and accessible data-testid attributes makes UI testing a breeze.",
    )
    p3 = Post(
        user_id=sneha.id,
        content="We are hiring Python Developers and QA Automation Engineers in Bengaluru! Check out the Jobs tab.",
    )
    db.session.add_all([p1, p2, p3])
    db.session.flush()

    db.session.add(Like(post_id=p1.id, user_id=priya.id))
    db.session.add(Comment(post_id=p1.id, user_id=priya.id, content="Congrats Aarav! Great milestone."))

    # 5. Connections
    db.session.add(Connection(requester_id=aarav.id, receiver_id=priya.id, status="accepted"))
    db.session.add(Connection(requester_id=rohan.id, receiver_id=aarav.id, status="pending"))

    # 6. Jobs
    jobs = [
        Job(
            posted_by=sneha.id,
            title="Python Developer",
            company="CloudNova Technologies",
            location="Bengaluru, India",
            job_type="Full-time",
            description="Design and build scalable Flask/FastAPI backend services and SQLAlchemy data pipelines.",
        ),
        Job(
            posted_by=sneha.id,
            title="QA Automation Engineer",
            company="VeriSoft Systems",
            location="Bengaluru, India",
            job_type="Full-time",
            description="Build end-to-end Selenium WebDriver + Pytest automation frameworks for modern React apps.",
        ),
        Job(
            posted_by=admin.id,
            title="Frontend React Developer",
            company="PixelCraft Labs",
            location="Hyderabad, India",
            job_type="Hybrid",
            description="Craft responsive, accessible React + Tailwind CSS interfaces.",
        ),
        Job(
            posted_by=admin.id,
            title="Data Analyst",
            company="InsightMetrics",
            location="Pune, India",
            job_type="Remote",
            description="Analyze product telemetry and build executive SQL/Python dashboards.",
        ),
    ]
    db.session.add_all(jobs)

    # 7. Messages & Notifications
    db.session.add(
        Message(
            sender_id=priya.id,
            receiver_id=aarav.id,
            content="Hi Aarav! Saw your post about the new microservice architecture.",
        )
    )
    db.session.add_all(
        [
            Notification(
                user_id=aarav.id,
                category="like",
                message="Priya Nair liked your post.",
            ),
            Notification(
                user_id=aarav.id,
                category="connection",
                message="Rohan Verma sent you a connection request.",
            ),
        ]
    )

    db.session.commit()
