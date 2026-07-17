from sqlalchemy import Column,Integer,String,ForeignKey
from sqlalchemy.orm import relationship
from database import Base

class Classroom(Base):
    __tablename__="classrooms"

    id=Column(Integer,primary_key=True,index=True)
    class_code=Column(String(20),unique=True)
    class_name=Column(String(100))
    max_students=Column(Integer)
    status=Column(String(20))

    students=relationship("Student",back_populates="classroom")


class Student(Base):
    __tablename__="students"

    id=Column(Integer,primary_key=True,index=True)
    student_code=Column(String(20),unique=True)
    full_name=Column(String(100))
    email=Column(String(100),unique=True)
    age=Column(Integer)
    gender=Column(String(20))

    class_id=Column(Integer,ForeignKey("classrooms.id"))

    classroom=relationship("Classroom",back_populates="students")


# Quan hệ 1-1

class User(Base):
    __tablename__="users"

    id=Column(Integer,primary_key=True)
    username=Column(String(50))

    profile=relationship(
        "UserProfile",
        uselist=False,
        back_populates="user"
    )


class UserProfile(Base):
    __tablename__="user_profiles"

    id=Column(Integer,primary_key=True)

    phone=Column(String(20))
    address=Column(String(200))

    user_id=Column(Integer,ForeignKey("users.id"),unique=True)

    user=relationship(
        "User",
        back_populates="profile"
    )


# Quan hệ N-N

class Course(Base):
    __tablename__="courses"

    id=Column(Integer,primary_key=True)
    course_name=Column(String(100))

    enrollments=relationship("Enrollment",back_populates="course")


class Enrollment(Base):
    __tablename__="enrollments"

    id=Column(Integer,primary_key=True)

    student_id=Column(Integer,ForeignKey("students.id"))
    course_id=Column(Integer,ForeignKey("courses.id"))

    student=relationship("Student")
    course=relationship("Course",back_populates="enrollments")