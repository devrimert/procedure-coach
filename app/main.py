from fastapi import FastAPI
from app.api.root import router as root_router
from app.api.sessions import router as sessions_router

app = FastAPI()

app.include_router(root_router)
app.include_router(sessions_router)