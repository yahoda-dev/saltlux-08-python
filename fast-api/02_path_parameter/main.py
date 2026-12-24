from fastapi import FastAPI
from enum import StrEnum

app = FastAPI()

@app.get("/")
async def root():
    return {"message":"안녕하세요."}


@app.get("/items/{item_id}")
async def read_item(item_id):
    return {"item_id":item_id}





# StrEnum은 Python 3.11 버전부터 지원하는 문자열 Enum이다.
# Enum은 다른 언어들과 같은 상수의 집합이다.
class Teacher(StrEnum):
    bear = "곰"
    gorilla = "고릴라"

@app.get("/teachers/{teachers_type}")
async def get_teacher(teachers_type: Teacher):
    if teachers_type is Teacher.bear:
        return {"message":"곰입니다."}
    else:
        return {"message":"고릴라입니다."}