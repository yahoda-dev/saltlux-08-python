from fastapi import APIRouter, status
from app.dependencies import TodoServiceDep
from app.schemas.todo import *

# Spring의 Controller에 해당하는 영역
router = APIRouter(prefix="/todos", tags=["todos"])


### 전체 조회
@router.get("", response_model=list[TodoResponse])
async def find_all_todos(service: TodoServiceDep, completed: bool | None = None):
    return service.get_todos(completed)


@router.get("/{todo_id}", response_model=TodoResponse)
async def find_todo(service: TodoServiceDep, todo_id: int):
    return service.get_todo(todo_id)
