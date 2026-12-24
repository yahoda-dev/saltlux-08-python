from fastapi import FastAPI

app = FastAPI()

@app.get("/")
async def root():
    return {"message":"hello, world"}


# 쿼리 파라미터: url 뒤에 key-value로 들어가는 파라미터
@app.get("/teachers/")
async def print_teacher_num(num: int, name:str = "홍길동"):
    return {
        "num":num,
        "name":name
            }


# 패스 파라미터랑 함께 쓰기
@app.get("/teachers/{teacher_id}")
async def print_teacher(teacher_id: int, name:str = "홍길동"):
    return {
        "num":teacher_id,
        "name":name
            }

# 인자 선택적으로 받기
@app.get("/teachers/{teacher_id}")
async def print_teacher(teacher_id: int, name:str | None = None):
    if name:
        return {"num":teacher_id, "name":name}
    else:
        return {"num":teacher_id}