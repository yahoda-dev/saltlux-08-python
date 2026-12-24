from fastapi import APIRouter
from app.dependencies import AiServiceDep

router = APIRouter(prefix="/ai", tags=["ai"])


@router.get("/hello")
async def say_hello(service: AiServiceDep):
    return await service.hello()
