from pydantic import BaseModel
from datetime import datetime


class LabBase(BaseModel):
    slug: str
    title: str
    description: str
    difficulty: str
    category: str
    is_active: bool


class LabResponse(LabBase):
    id: int
    created_at: datetime

    class Config:
        from_attributes = True