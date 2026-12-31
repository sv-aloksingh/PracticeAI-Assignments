from pydantic import BaseModel, Field

class Student(BaseModel):
    name: str

class Students(Student):
    id: int

