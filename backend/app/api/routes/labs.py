from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from app.db.session import SessionLocal
from app.schemas.lab import LabResponse
from app.services.lab_service import get_all_labs, get_lab_by_id

router = APIRouter(prefix="/labs", tags=["Labs"])


def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


@router.get("/", response_model=list[LabResponse])
def list_labs(db: Session = Depends(get_db)):
    return get_all_labs(db)


@router.get("/{lab_id}", response_model=LabResponse)
def get_lab(lab_id: int, db: Session = Depends(get_db)):
    lab = get_lab_by_id(db, lab_id)
    if not lab:
        raise HTTPException(status_code=404, detail="Lab not found")
    return lab