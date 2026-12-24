# 의존성 주입을 위한 저장소
# 라우터에는 TodoService를 연결, 서비스에는 TodoRepository를 연결(실습에서는 List로 대체한다)

from fastapi import Depends as dep
from typing import Annotated
from app.service.todo_service import TodoService
from app.repositories.todo_repository import TodoRepository

todo_repository = TodoRepository()

def get_todo_repository() -> TodoRepository:
    return todo_repository

# Annotated를 이용해서 fast api가 읽을 정보를 추가
# Depends의 역할 : 해당 함수를 호출해 반환 값을 repository에 넣으라는 의미
def get_todo_service(repository:Annotated[TodoRepository, dep(get_todo_repository)]) -> TodoService:
    return TodoService(repository)



# Router에 등록
# Annotated : 클래스의 추가 정보를 붙이는 문법
TodoServiceDep = Annotated[TodoService, dep(get_todo_service)]
