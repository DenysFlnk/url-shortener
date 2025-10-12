import plyvel
from dotenv import load_dotenv
from fastapi import FastAPI

from routers import redirect, shortener


def init_app():
    load_dotenv()

    _api = FastAPI()

    _api.include_router(
        shortener.router, prefix="/api/v1/shortener", tags=["shortener"]
    )
    _api.include_router(redirect.router, tags=["redirect"])

    _api.state.db = plyvel.DB("short_url_db", create_if_missing=True)

    return _api


app = init_app()


@app.on_event("shutdown")
def close_db():
    app.state.db.close()
