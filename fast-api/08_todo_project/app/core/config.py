from pydantic_settings import BaseSettings, SettingsConfigDict
from pydantic import SecretStr



# 환경 설정
class Settings(BaseSettings):
    # BaseSettings의 설정을 읽고 처리하는 방식을 정의한다
    model_config = SettingsConfigDict(
        env_file = ".env",         # env 파일의 경로
        env_file_encoding="utf-8", # 해석 방식
        extra="ignore"             # env 파일에 Settings의 필드로 선언하지 않은 항목이 있으면 건너뛴다.
)

    app_name: str = "Todo API"
    #luxia_api_key:str = SecretStr # 출력해도 값이 보이지 않는 특별한 문자열


settings = Settings()