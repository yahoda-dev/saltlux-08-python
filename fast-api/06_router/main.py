from fastapi import FastAPI
from pydantic import BaseModel
from routers import student_router as srouter
from routers import teacher_router as trouter

app = FastAPI()

app.include_router(srouter.student)
app.include_router(trouter.teacher)

@app.get("/")
async def root():
    return {"message":"hello, world"}
