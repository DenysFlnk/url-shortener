import os

import base62
from fastapi import APIRouter, Request
from plyvel import DB
from pydantic import BaseModel, Field

import db.db as database

router = APIRouter()


class ShortenRequest(BaseModel):
    long_url: str = Field(examples=["google.com/asfwe123fgvk31231fkv"], min_length=1)


class ShortenResponse(BaseModel):
    short_url: str = Field(examples=["base_url.com/Dfs22"])


@router.post("/shorten")
def shorten(request: Request, body: ShortenRequest):
    db: DB = request.app.state.db

    id = database.get_next_id(db)
    base_url = os.environ.get("BASE_APP_URL")

    short_url = f"{base_url}/{base62.encode(id)}"
    database.put_short_url(db, body.long_url, short_url)

    return ShortenResponse(short_url=short_url)
