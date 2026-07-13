from my_fastapi_project.app.database import get_db
from fastapi import Depends, Request
from sqlalchemy.orm import Session
from my_fastapi_project.app.models.student import CreateTable



def create_student(student: dict, db: Session):
    new_student = CreateTable(
        full_name = student["full_name"],
        email = student["email"],
        major = student["major"],
        gpa = student["gpa"]
    )
    db.add(new_student)
    db.commit()
    db.refresh(new_student)
    return new_student

def get_all_student(db: Session = Depends(get_db)):
    return db.query(CreateTable).all()

def get_find_by_id(student_id: int, db: Session = Depends(get_db)):
    return db.query(CreateTable).filter(CreateTable.id == student_id).first()

def up_student(student_id: int, student: dict, db: Session = Depends(get_db)):
    student_update = db.query(CreateTable).filter(CreateTable.id == student_id).first()
    if student_update is None:
        return None
    student_update.full_name =student["full_name"]
    student_update.email =student["email"]
    student_update.major =student["major"]
    student_update.gpa =student["gpa"]
    db.commit()
    db.refresh(student_update)
    return student_update

def delete_student(student_id: int, student: dict, db: Session = Depends(get_db)):
    student_del = db.query(CreateTable).filter(CreateTable.id == student_id).first()
    if student_del is None:
        return None
    db.delete(student_del)
    db.commit()
    return 1