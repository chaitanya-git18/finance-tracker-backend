from fastapi import FastAPI
from app.routes import router

app = FastAPI(title="Finance Tracker API")

app.include_router(router)
