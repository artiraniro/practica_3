#video extraido de ...
# https://www.youtube.com/watch?v=-dcAxOEIYm4

#https://www.youtube.com/watch?v=M9EuntHcQVo
# conectado con github

#Rama para Chumioque

from fastapi import Depends, FastAPI, HTTPException
from sqlmodel import Session,select
from models import Student, Course,Enrollment, StudentRead, StudentCreate,StudentUpdate
from session import create_db_and_tables, get_session
import session
from typing import List

app=FastAPI()

@app.on_event("startup")
def startup():
    create_db_and_tables()



@app.get("/")
def root():
    return {"Hello": "World Bienvenidos al curso de Programacion WEB"}


@app.post("/students",response_model=StudentRead)
def create_student(student: StudentCreate, session: Session = Depends(get_session)):
    db_student=Student.model_validate(student)
    session.add(db_student)
    session.commit()
    session.refresh(db_student)
    return db_student


@app.get("/students",response_model=List[StudentRead])
def read_students(session: Session = Depends(get_session)):
    statement=select(Student)
    students=session.exec(statement).all()
    return students

@app.get("/students/{student_id}",response_model=StudentRead)
def read_student(student_id:int, session: Session = Depends(get_session)):
    student=session.get(Student,student_id)
    if not student:
        raise HTTPException(status_code=404, detail="Student not found")
    return student


@app.patch("/students/{student_id}",response_model=StudentRead)
def update_student(student_id:int, student_update: StudentUpdate, session: Session = Depends(get_session)):
    student=session.get(Student,student_id)

    if not student:
        raise HTTPException(status_code=404, detail="Student not found")
    
    student_data=student_update.model_dump(exclude_unset=True)

    for key,value in student_data.items():
        setattr(student,key,value)

    session.add(student)
    session.commit()
    session.refresh(student)
    return student

@app.put("/students/{student_id}", response_model=StudentRead)
def replace_student(student_id: int, student_data: StudentCreate, session: Session = Depends(get_session)):
    student = session.get(Student, student_id)
    if not student:
        raise HTTPException(status_code=404, detail="Student not found")

    student.name = student_data.name
    student.email = student_data.email
    student.age = student_data.age

    session.add(student)
    session.commit()
    session.refresh(student)
    return student

@app.delete("/students/{student_id}")
def delete_student(student_id:int, session: Session = Depends(get_session)):
    student=session.get(Student,student_id)
    if not student:
        raise HTTPException(status_code=404, detail="Student not found")
    
    session.delete(student)
    session.commit()
    return {"message": "Student deleted successfully"}  
