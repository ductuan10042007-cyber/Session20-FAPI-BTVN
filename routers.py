from fastapi import APIRouter,Depends,HTTPException,Request,status
from sqlalchemy.orm import Session
from sqlalchemy import or_

from database import get_db
from models import Student,Classroom
from schemas import StudentCreate
from response import success_response

router=APIRouter(prefix="/students",tags=["Students"])


@router.get("")
def get_students(
    request:Request,
    keyword:str=None,
    class_id:int=None,
    db:Session=Depends(get_db)
):

    query=db.query(Student)

    if keyword:
        query=query.filter(
            or_(
                Student.full_name.contains(keyword),
                Student.student_code.contains(keyword),
                Student.email.contains(keyword)
            )
        )

    if class_id:
        query=query.filter(Student.class_id==class_id)

    students=query.all()

    return success_response(
        200,
        "Success",
        students,
        request.url.path
    )


@router.get("/{student_id}")
def get_student(
    student_id:int,
    request:Request,
    db:Session=Depends(get_db)
):

    student=db.query(Student).filter(
        Student.id==student_id
    ).first()

    if not student:
        raise HTTPException(
            status_code=404,
            detail="Student not found"
        )

    return success_response(
        200,
        "Success",
        student,
        request.url.path
    )


@router.post("",status_code=status.HTTP_201_CREATED)
def create_student(
    data:StudentCreate,
    request:Request,
    db:Session=Depends(get_db)
):

    classroom=db.query(Classroom).filter(
        Classroom.id==data.class_id
    ).first()

    if not classroom:
        raise HTTPException(404,"Class not found")

    if classroom.status!="active":
        raise HTTPException(400,"Class inactive")

    total=db.query(Student).filter(
        Student.class_id==data.class_id
    ).count()

    if total>=classroom.max_students:
        raise HTTPException(400,"Class is full")

    if db.query(Student).filter(
        Student.student_code==data.student_code
    ).first():
        raise HTTPException(400,"Student code existed")

    if db.query(Student).filter(
        Student.email==data.email
    ).first():
        raise HTTPException(400,"Email existed")

    student=Student(**data.model_dump())

    db.add(student)
    db.commit()
    db.refresh(student)

    return success_response(
        201,
        "Created",
        student,
        request.url.path
    )


@router.put("/{student_id}")
def update_student(
    student_id:int,
    data:StudentCreate,
    request:Request,
    db:Session=Depends(get_db)
):

    student=db.query(Student).filter(
        Student.id==student_id
    ).first()

    if not student:
        raise HTTPException(404,"Student not found")

    classroom=db.query(Classroom).filter(
        Classroom.id==data.class_id
    ).first()

    if not classroom:
        raise HTTPException(404,"Class not found")

    if classroom.status!="active":
        raise HTTPException(400,"Class inactive")

    total=db.query(Student).filter(
        Student.class_id==data.class_id
    ).count()

    if student.class_id!=data.class_id:
        if total>=classroom.max_students:
            raise HTTPException(400,"Class full")

    code=db.query(Student).filter(
        Student.student_code==data.student_code,
        Student.id!=student_id
    ).first()

    if code:
        raise HTTPException(400,"Student code existed")

    email=db.query(Student).filter(
        Student.email==data.email,
        Student.id!=student_id
    ).first()

    if email:
        raise HTTPException(400,"Email existed")

    for key,value in data.model_dump().items():
        setattr(student,key,value)

    db.commit()
    db.refresh(student)

    return success_response(
        200,
        "Updated",
        student,
        request.url.path
    )