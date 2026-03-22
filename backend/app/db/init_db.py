from app.db.session import engine, SessionLocal
from app.db.base import Base
from app.models.lab import Lab


def init_db() -> None:
    Base.metadata.create_all(bind=engine)

    db = SessionLocal()
    try:
        existing = db.query(Lab).first()
        if not existing:
            seed_labs = [
                Lab(
                    slug="pod-basics",
                    title="Pod Basics",
                    description="Create a pod named web-pod using nginx:1.25 and ensure it is running.",
                    difficulty="beginner",
                    category="kubernetes-basics",
                    instructions_path="labs/beginner/pod-basics/instructions.md",
                    manifest_path="labs/beginner/pod-basics/manifest.yaml",
                    validator_path="labs/beginner/pod-basics/validator.py",
                    is_active=True,
                )
            ]
            db.add_all(seed_labs)
            db.commit()
    finally:
        db.close()