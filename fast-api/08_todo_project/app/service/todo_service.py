# 비즈니스 로직을 담당하는 서비스 모듈
from app.repositories.todo_repository import TodoRepository
from app.models.todo import Todo



class TodoService:
    def __init__(self, repository: TodoRepository):
        self.repository = repository

    def get_todos(self, completed: bool | None = None) -> list[Todo]:
        return self.repository.find_all(completed)