from fastapi import FastAPI
from fastapi import HTTPException
from schemas import *

from itertools import count

app = FastAPI()

#호출할 때마다 1씩 증가한 값을 반환해주는 함수
# Todo의 id 값으로 쓰기 위한 것
id_generator = count(1) 


# DB 대신 메모리에 Todo를 저장
todos: list[Todo] = [
    Todo(id=next(id_generator), task = "FastAPI 프로젝트 실행하기"),
    Todo(id=next(id_generator), task = "TODO API 목록 만들기 실습"),
]

# 유틸 함수
def get_todo(todo_id:int) -> Todo:
    for todo in todos:
        if todo.id == todo_id:
            return todo
    raise HTTPException(status_code=404, detail="찾으시는 번호의 Todo가 존재하지 않습니다.")


# Todo 단건 조회
@app.get("/todos/{todo_id}")
async def find_todo(todo_id:int) -> ApiResponse:
    todo = get_todo(todo_id)
    return ApiResponse(
        success= True,
        data = todo,
        message= "단건 조회에 성공하였습니다."
    )


# Todo 목록 조회
@app.get("/todos")
async def find_todos() -> ApiResponse:
    return ApiResponse(
        success= True,
        data = todos,
        message= "목록 조회에 성공하였습니다."
    )

# Todo 등록
@app.post("/todos")
async def add_todo(request: TodoAdd)  -> ApiResponse:
    todo = Todo(
        id = next(id_generator),
        task = request.task
    )
    todos.append(todo)
    return ApiResponse(
        success= True,
        data = todo,
        message= "할 일 등록에 성공하였습니다."
    )


# Todo 수정
@app.patch("/todos/{todo_id}")
async def update_todo(todo_id:int, request: TodoUpdate)  -> ApiResponse:
    todo = get_todo(todo_id)

    if request.task is not None:
        todo.task = request.task

    if request.is_completed is not None:
        todo.is_completed = request.is_completed

    return ApiResponse(
        success= True,
        data = todo,
        message= "할 일 수정에 성공하였습니다."
    )

# TODO: Todo 삭제
@app.delete("/todos/{todo_id}")
async def remove_todo(todo_id:int) -> ApiResponse:
    todo = get_todo(todo_id)
    todos.remove(todo)
    return ApiResponse(
        success= True,
        message= "삭제 완료."
    )