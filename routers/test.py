from fastapi import APIRouter, Response

router = APIRouter()


@router.get("/ping")
async def ping():
    return Response(status_code=200)
