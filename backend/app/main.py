from fastapi import FastAPI
from app.api.router import api_router
from app.core.config import settings
from app.db.init_db import init_db

app = FastAPI(
    title=settings.APP_NAME,
    debug=settings.APP_DEBUG,
)


@app.on_event("startup")
def on_startup():
    init_db()


app.include_router(api_router)