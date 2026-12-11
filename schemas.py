from pydantic import BaseModel, EmailStr, Field
from typing import Optional

class StudentCreate(BaseModel):
    name: str = Field(min_length=2, max_length=100)
    email: EmailStr
    age: int = Field(ge=16, le=100)
    course: str = Field(min_length=2, max_length=100)

class StudentUpdate(BaseModel):
    name: Optional[str] = Field(default=None, min_length=2, max_length=100)
    email: Optional[EmailStr] = None
    age: Optional[int] = Field(default=None, ge=16, le=100)
    course: Optional[str] = Field(default=None, min_length=2, max_length=100)

class Student(BaseModel):
    id: int
    name: str
    email: EmailStr
    age: int
    course: str

    class Config:
        from_attributes = True
