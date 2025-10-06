from fastapi import FastAPI

from routers import test


def init_app():
    _api = FastAPI()
    _api.include_router(test.router, prefix="/api/v1/test", tags=["test"])
    return _api


app = init_app()
