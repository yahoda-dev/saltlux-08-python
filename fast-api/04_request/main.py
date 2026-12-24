from fastapi import FastAPI, Request
from pydantic import BaseModel

app = FastAPI()

@app.get("/")
async def root():
    return {"message":"hello, world"}

@app.post("/items")
async def get_item(request: Request):
    host = request.client.host  # 클라이언트의 IP를 가져온다.
    content_type = request.headers.get("Content-Type")
    body = await request.body() # bytes로 본문을 반환하기 때문에 응답을 담기 위해서는 다 받고 응답해야 함
    return {
        "clientHost" : host,
        "Content-Type":content_type,
        "Body": body.decode()
    }



# Request Body
# Class 타입으로 BaseModel을 상속 받아서 구현한다.
class Teacher(BaseModel):
    is_working: bool
    name:str
    nickname:str | None = None

@app.post("/teachers")
async def teacher_info(teacher: Teacher):
    if teacher.nickname:
        return f"""안녕하세요, {teacher.nickname}님.
        현재 재직 여부는 {teacher.is_working}이고,
        실명은 {teacher.name}입니다."""
    else:
        return f"""안녕하세요, 닉네임 없음님.
        현재 재직 여부는 {teacher.is_working}이고,
        실명은 {teacher.name}입니다.""" 





# 점심 먹기 전 연습 문제~

class Student(BaseModel):
    name:str
    age:int


@app.post("/test/{student_no}")
async def test_func(student_no:int, lecture_name:str, student:Student):
    return f"""
    {student.name} 학생({student.age})의
    학생 번호는 {student_no}이고, 수업명은 {lecture_name}입니다.
    """