from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from app.db.session import SessionLocal
from app.schemas.lab_attempt import StartAttemptRequest, LabAttemptResponse
from app.services.attempt_service import start_lab_attempt, get_attempt_by_id

router = APIRouter(prefix="/attempts", tags=["Attempts"])


def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


@router.post("/start/{lab_id}", response_model=LabAttemptResponse)
def start_attempt(lab_id: int, payload: StartAttemptRequest, db: Session = Depends(get_db)):
    attempt = start_lab_attempt(db=db, user_id=payload.user_id, lab_id=lab_id)
    if not attempt:
        raise HTTPException(status_code=404, detail="Lab not found")
    return attempt


@router.get("/{attempt_id}", response_model=LabAttemptResponse)
def get_attempt(attempt_id: int, db: Session = Depends(get_db)):
    attempt = get_attempt_by_id(db, attempt_id)
    if not attempt:
        raise HTTPException(status_code=404, detail="Attempt not found")
    return attempt