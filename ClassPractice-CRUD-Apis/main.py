from fastapi import FastAPI, HTTPException
from models import StudentCreate, Student, StudentUpdate
from database import read_students, write_students

app = FastAPI(title="Student Management System")

# Helper functions
def generate_id(students: list[dict]) -> int:
    biggest_id = 0
    for student in students:
        if student["id"] > biggest_id:
            biggest_id = student["id"]
        
    return biggest_id + 1

def find_student(students: list[dict], student_id: int) -> dict | None:
    for student in students:
        if student["id"] == student_id:
            return student
    
    return None
    

# This is just a home endpoint to see if server is running fine.
@app.get("/")
def get_home():
    return {
        "message": "Welcome to the Student Management System API, Go to /docs to try it out."
    }

#c --> Create --> Sending the data ti the server --> POST -> Writing in the dB
@app.post("/students")
def create_student(new_student: StudentCreate) -> Student:
    students = read_students()
    student = new_student.model_dump()
    student["id"] = generate_id(students)
    students.append(student)
    write_students(students)
    return student

#R --> Read --> Getting data from the server --> GET -> Reading from the DB
@app.get("/students")
def get_all_students() -> list[Student]:
    students = read_students()
    return students

@app.get("/students/{student_id}") # -> Reading from the DB
def get_one_student(student_id: int) -> Student:
    students = read_students()
    student = find_student(students, student_id)
    if student is None:
        raise HTTPException(status_code=404, detail="Student not found")
    return student

#U --> Update (Put/Patch) --> PUT / PATCH -> Writing in the DB
@app.put("/students/{student_id}")
def replace_student(student_id: int, updated: StudentCreate) -> Student:
    students = read_students()
    student = find_student(students, student_id)
    
    if student is None:
        raise HTTPException(status_code=404, detail="Student not found")
    new_data = updated.model_dump()
    
    student["name"] = new_data["name"]
    student["age"] = new_data["age"]
    student["course"] = new_data["course"]
    student["is_active"] = new_data["is_active"]
    
    write_students(students)
    return student
    

@app.patch("/students/{student_id}")
def update_student(student_id: int, changes: StudentUpdate) -> Student:
    students = read_students()
    student = find_student(students, student_id)
    
    if student is None:
        raise HTTPException(status_code=404, detail="Student not found")
    
    new_data = changes.model_dump(exclude_unset=True)
    print(new_data)
    for key, value in new_data.items():
        student[key] = value
    
    write_students(students)
    return student
    
    

#D --> Delete --> DELETE -> Writing in the DB
@app.delete("/students/{student_id}")
def delete_student(student_id: int) -> dict:
    students = read_students()
    student = find_student(students, student_id)
    
    if student is None:
        raise HTTPException(status_code=404, detail="Student not found")
    
    students.remove(student)
    write_students(students)
    
    return {
        "message": f"Student with id {student_id} has been deleted!"
    }