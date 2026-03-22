from sqlalchemy.orm import Session
from app.models.lab_attempt import LabAttempt
from app.models.lab import Lab


def generate_namespace(user_id: int, lab_slug: str) -> str:
    return f"lab-user{user_id}-{lab_slug}"


def start_lab_attempt(db: Session, user_id: int, lab_id: int):
    lab = db.query(Lab).filter(Lab.id == lab_id).first()
    if not lab:
        return None

    namespace = generate_namespace(user_id=user_id, lab_slug=lab.slug)

    attempt = LabAttempt(
        user_id=user_id,
        lab_id=lab_id,
        namespace=namespace,
        status="started",
        score=0
    )
    db.add(attempt)
    db.commit()
    db.refresh(attempt)
    return attempt


def get_attempt_by_id(db: Session, attempt_id: int):
    return db.query(LabAttempt).filter(LabAttempt.id == attempt_id).first()