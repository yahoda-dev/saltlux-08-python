from pydantic import BaseModel
from pydantic import Field
from typing import Generic, TypeVar

T = TypeVar("T")


class Todo(BaseModel):
    id: int
    task: str
    is_completed : bool = False


# 수정 요청에서 받을 Request Body 모델
class TodoUpdate(BaseModel):
    # Optional 속성은 Field에 default를 None으로 해주는 것이 좋다고 함
    task:str | None = Field(default = None, min_length=1, max_length=200)
    is_completed: bool | None = None

class TodoAdd(BaseModel):
    task:str = Field(default = None, min_length=1, max_length=200)

class ApiResponse(BaseModel, Generic[T]):
    success: bool
    data: T | None = None
    message: str | None = None