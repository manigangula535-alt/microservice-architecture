from fastapi import FastAPI
from pydantic import BaseModel

app=FastAPI()

class Student(BaseModel):
    id:int
    name:str
students=[]
@app.get("/students")
def get_students():
    return {"students":students}
@app.post("/students")
def add_student(student:Student):
    students.append(student)
    return {"message": "Student added successfully", "student":student}
