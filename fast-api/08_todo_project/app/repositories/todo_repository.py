from app.models.todo import Todo


class TodoRepository:
    def __init__(self) -> None:
        self.todos: list[Todo] = [
            Todo(id=1, task="FastAPI 프로젝트 실행하기"),
            Todo(id=2, task="TODO API 목록 만들기 실습"),
        ]
        self.next_id = 3

    def find_all(self, completed: bool | None = None) -> list[Todo]:
        result = self.todos[::-1]
        if completed is not None:
            result = [todo for todo in result if todo.is_completed == completed]
        return result

    def find_by_id(self, todo_id: int) -> Todo | None:
        for todo in self.todos:
            if todo.id == todo_id:
                return todo
        return None
