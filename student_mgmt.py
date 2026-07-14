from fastapi import FastAPI, HTTPException, status
from pydantic import BaseModel, Field, EmailStr

app = FastAPI()
class Student(BaseModel):
    id: int = Field(gt=0, description="ID must be a positive integer")
    name: str = Field(min_length=2, max_length=50, pattern=r"^[a-zA-Z\s]+$")
    age: int = Field(ge=18, le=100, description="Age must be between 18 and 100")
    email: EmailStr
    course: str = Field(min_length=3, max_length=30)
    marks: float = Field(ge=0.0, le=100.0, description="Marks must be between 0 and 100")

students = {}

@app.post('/student/',status_code=status.HTTP_201_CREATED)
def create_student(new_student: Student):
    if new_student.id in students:
        raise HTTPException(status_code=400, detail="Student ID already exists, Try another Id")
    students[new_student.id] = new_student
    return {
        "message": f"Student created with {new_student.id} ",
        "data": new_student
    }

@app.get('/student/')
def get_all_student(name: str | None = None, course: str | None = None, limit: int = 10, sort : int = 0):
    result = list(students.values())
    if name:
        result = [st for st in result if st.name.lower() == name.lower()]

    if course:
        result = [st for st in result if st.course.lower() == course.lower()]
    if sort == 0:
        result.sort(key=lambda st: st.name)
    elif sort == 1:
        result.sort(key=lambda st: st.name, reverse=True)
    return result[:limit]

@app.get('/student/{id}')
def get_student(id):
    return students.get(id)

@app.put('/student/{id}')
def update_student(id, new_student: Student):
    if id != new_student.id:
        raise HTTPException(
            status_code=400,
            detail="Path id and body id must match"
        )
    if id in students : 
        students[id] = new_student
    else: 
        raise HTTPException(
            status_code=404,
            detail="Student not found"
        )
    return {
            "message": "Student details updated"
        }

@app.delete('/student/{id}')
def delete_student(id):
    if id in students : 
        students.pop(id)
    else: 
        raise HTTPException(
            status_code=404,
            detail="Student not found"
        )
    return {
            "message": "Student delete"
        }

