from fastapi import APIRouter ,status
from app.schemas.session import SessionCreate

router = APIRouter(prefix="/sessions", tags=["sessions"])

@router.post("/", status_code=status.HTTP_201_CREATED)
def create_session(session: SessionCreate):
    return {
        "message": "Session created successfully.",
        "data": session.model_dump()
    }