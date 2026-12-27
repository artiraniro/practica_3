from typing import  Optional,List
from fastapi import FastAPI,HTTPException, Depends  
from sqlmodel import SQLModel, Field,Relationship, create_engine,Session, select
from models import Student, Course, Enrollment


sqlite_file_name = "school.db"
sqlite_url = f"sqlite:///{sqlite_file_name}"
connect_args = {"check_same_thread": False}

engine = create_engine(sqlite_url, echo=True, connect_args=connect_args)  
 
 
 
def create_db_and_tables():
    SQLModel.metadata.create_all(engine)    


def get_session():
    with Session(engine) as session:
        yield session
