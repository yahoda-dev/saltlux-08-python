from fastapi import APIRouter

# 모듈 안에서 사용되는 공통 API를 작성 가능

teacher = APIRouter(
    # 스프링의 Mapping Annotatoin과 유사
    prefix = "/api/teachers",
    tags=["teachers"]
)


@teacher.get("/")
async def get_teacher():
    return {"message": "선생입니다."}