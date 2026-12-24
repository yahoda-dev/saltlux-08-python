from fastapi import FastAPI
from app.core.config import settings
from app.core.exceptions import register_exception_handlers
from app.routers import todo_router
from app.routers import ai_router

# main은 App을 만들고 각 기능들을 등록하는 역할만 한다.


app = FastAPI(title=settings.app_name)
app.include_router(todo_router.router)
app.include_router(ai_router.router)


# 공통 예외 처리 등록
register_exception_handlers(app)


@app.get("/health", tags=["health"])
async def health() -> dict[str, str]:
    return {"stats": "ok"}
