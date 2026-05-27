from fastapi import APIRouter

router = APIRouter(prefix="/system", tags=["system"])

@router.get("/")
def read_root():
    return {"message": "Procedure Coach API is running."}


@router.get("/health")
def health_check():
    return {"status": "ok"}