from dataclasses import dataclass


# @dataclass: __init__ 등의 기본 메서드를 자동으로 만들어 준다.

@dataclass # <- 롬복 같은 친구
class Todo():
    id: int
    task: str
    is_completed : bool = False

