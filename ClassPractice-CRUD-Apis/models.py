from pydantic import BaseModel, Field

class StudentCreate(BaseModel):
    name: str = Field(min_length=1, max_length=100)
    age : int = Field(ge=4, le=120)
    course: str
    is_inactive: bool = True

class Student(StudentCreate):
    id: int

class StudentUpdate(BaseModel):
    name : str | None = Field(default=None, min_length=1, max_length=100)
    age : int | None = Field(default=None, ge=4, le=120)
    course : str | None = None
    is_inactive : bool | None = None