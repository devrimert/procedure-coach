from fastapi import APIRouter
from app.schemas.session import SessionCreate

router = APIRouter(prefix="/sessions", tags=["sessions"])

@router.post("/")
def create_session(session: SessionCreate):
    return {
        "message": "Session created successfully.",
        "data": session.model_dump()
    }