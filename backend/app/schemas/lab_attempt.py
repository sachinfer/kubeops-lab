from pydantic import BaseModel
from datetime import datetime
from typing import Optional


class StartAttemptRequest(BaseModel):
    user_id: int


class LabAttemptResponse(BaseModel):
    id: int
    user_id: int
    lab_id: int
    namespace: str
    status: str
    score: int
    started_at: datetime
    finished_at: Optional[datetime] = None

    class Config:
        from_attributes = True