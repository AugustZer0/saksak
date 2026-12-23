from datetime import date
from pydantic import BaseModel, Field, EmailStr, model_validator, field_validator

class SignUpRequest(BaseModel):
    email: EmailStr = Field(max_length=128)
    password: str = Field(min_length=8, max_length=20)
    password_check: str = Field(min_length=8, max_length=20)
    nickname: str = Field(min_length=2, max_length=20)
    name: str = Field(min_length=2, max_length=20)
    birth: date = Field(examples=["19990101"])
    phone: str = Field(pattern=r"^010[0-9]{8}$")

    # 비밀번호 확인 검증
    @model_validator(mode="after")
    def check_password(self):
        if self.password != self.password_check:
            raise ValueError("비밀번호가 일치하지 않습니다.")
        return self
    
    # 생년월일 YYYYMMDD 형식 검증
    @field_validator("birth", mode="before")
    @classmethod
    def parse_birth(cls, value):
        return date.fromisoformat(str(value))  # YYYY-MM-DD 형식으로 변환

class SignUpResponse(BaseModel):
    email: EmailStr
    nickname: str
    name: str
    birth: date
