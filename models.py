from sqlmodel import Relationship, SQLModel, Field
from typing import Optional,List

"""...
class Enrollment(SQLModel, table=True):
    id: Optional[int] = Field(default=None, primary_key=True)
    student_id: int = Field(foreign_key="student.id")
    course_id: int = Field(foreign_key="course.id")
..."""
    


class Enrollment(SQLModel, table=True):    
    student_id: Optional[int]= Field(default=None,foreign_key="student.id",primary_key=True)
    course_id:  Optional[int]= Field(default=None,foreign_key="course.id",primary_key=True)


"""...
class Student(SQLModel, table=True):
    id: Optional[int] = Field(default=None, primary_key=True)
    name: str
    email: str=Field(index=True, unique=True)
    age: int

courses: List["Course"] = Relationship(back_populates="students", link_model=Enrollment)


class Course(SQLModel, table=True):
    id: Optional[int] = Field(default=None, primary_key=True)
    title: str
    teacher: str
    credits: int

students: List[Student] = Relationship(back_populates="courses", link_model=Enrollment) 
..."""


class StudentBase(SQLModel):
   # id: Optional[int] = Field(default=None, primary_key=True)
    name: str
    email: str=Field(index=True, unique=True)
    age: int

class StudentCreate(StudentBase):
       pass

class StudentRead(StudentBase):
    id: int
    class Config:
        #orm_mode = True
        from_attributes = True

class Student(StudentBase, table=True):
    id: Optional[int] = Field(default=None, primary_key=True)
    courses: List["Course"] = Relationship(back_populates="students", link_model=Enrollment)    

class StudentUpdate(SQLModel):
    name: Optional[str] = None
    email: Optional[str] = None
    age: Optional[int] = None

#****************************************************************************************************

class CourseBase(SQLModel):
    #id: Optional[int] = Field(default=None, primary_key=True)
    title: str
    teacher: str
    credits: int

class CourseCreate(CourseBase):
    pass

class CourseRead(CourseBase):
    id: int
    class Config:
        #orm_mode = True
        from_attributes = True

class Course(CourseBase, table=True):
    id: Optional[int] = Field(default=None, primary_key=True)
    students: List["Student"] = Relationship(back_populates="courses", link_model=Enrollment)    

class courseupdate(SQLModel):
    title: Optional[str] = None
    teacher: Optional[str] = None
    credits: Optional[int] = None