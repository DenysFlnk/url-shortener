import os

from fastapi import APIRouter, Request, status
from fastapi.exceptions import HTTPException
from fastapi.responses import RedirectResponse
from plyvel import DB

import db.db as database

router = APIRouter()


@router.get("/{suffix}")
def redirect(request: Request, suffix: str):
    db: DB = request.app.state.db
    base_url = os.environ.get("BASE_APP_URL")
    short_url = f"{base_url}/{suffix}"

    long_url = database.get_long_url(db=db, short_url=short_url)

    if long_url is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND, detail="Page not found"
        )

    return RedirectResponse(long_url, status_code=status.HTTP_307_TEMPORARY_REDIRECT)
