from fastapi import FastAPI, Response
from pydantic import BaseModel

app = FastAPI()

@app.get("/")
async def root():
    return {"message":"hello, world"}



class Teacher(BaseModel):
    name : str
    teacher_id : int
    nickname : str



@app.get("/teachers/{teacher_id}")
async def get_teacher(teacher_id: int) -> Teacher:
    return Teacher(
        name = "jiwon",
        teacher_id=teacher_id,
        nickname="None"
    )