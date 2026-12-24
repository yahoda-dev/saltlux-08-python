from fastapi import FastAPI, Request
from fastapi.responses import JSONResponse


class AppError(Exception):
    status_code = 404
    code = "BAD_REQUEST"

    def __init__(self, message: str):
        super().__init__(message)
        self.message = message


class TodoNotFoundError(AppError):
    status_code = 400
    code = "BAD_REQUEST"

    def __init__(self, todo_id: str):
        super().__init__(f"{todo_id}번 Todo를 찾을 수 없습니다.")


# 스프링의 Controller Advice처럼 공통 예외 처리를 할 수 있음
# AppError를 상속한 예외가 발생하면 같은 형식으로 처리할 수 있음.


def register_exception_handlers(app: FastAPI) -> None:

    @app.exception_handler(AppError)
    async def handle_app_error(request: Request, error: AppError):
        return JSONResponse(
            status_code=error.status_code,
            content={"code": error.code, "message": error.message},
        )
