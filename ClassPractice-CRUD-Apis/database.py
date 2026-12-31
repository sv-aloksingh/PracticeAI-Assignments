import json 
import os 

DB_FILE = "db.json"

def read_students() -> list[dict]:
    if not os.path.exists(DB_FILE):
        return []
    
    with open(DB_FILE, "r", encoding="utf-8") as file:
        students = json.load(file)
    
    return students

def write_students(students: list[dict]) -> None:
    with open(DB_FILE, "w", encoding="utf-8") as file:
        json.dump(students, file, indent=4) 