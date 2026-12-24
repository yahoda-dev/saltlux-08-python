from models.schemas


class TodoRepository:
    def __init__(self) -> None:
        self.todos : list[Todo] = []