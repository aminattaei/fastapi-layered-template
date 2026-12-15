from fastapi import FastAPI

from app.core.config import settings
from app.web.api import api_router


def create_app() -> FastAPI:
    app = FastAPI(title=settings.app_name, debug=settings.debug)
    app.include_router(api_router, prefix="/api")
    return app


app = create_app()
