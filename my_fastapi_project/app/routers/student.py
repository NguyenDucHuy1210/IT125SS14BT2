from fastapi import APIRouter, status, HTTPException, Depends, Request
from sqlalchemy import text
from sqlalchemy.orm import Session
from my_fastapi_project.app.database import get_db
from my_fastapi_project.app.services.student import create_student, get_all_student, get_find_by_id, up_student,delete_student
from my_fastapi_project.app.schemas.student import ResponseAPI , inforstudent
router = APIRouter(prefix="/students", tags=["Students"])

@router.get("/database", tags=["Database"], status_code=status.HTTP_200_OK)
def get_database(db: Session = Depends(get_db)):
    db.execute(text("SELECT 1"))
    return {
        "message": "Đã kết nối thành công!"
    }

@router.get("/students", tags=["Students"], status_code=status.HTTP_200_OK)
def createstudent(request :Request, db: Session = Depends(get_db)):
    students = get_all_student(db)
    return ResponseAPI(
        statuscode=status.HTTP_200_OK,
        message="Lấy thành công",
        data=students,
        error= None,
        path= request.url.path
    )

@router.get("/students{student_id}", tags=["Students"], status_code=status.HTTP_200_OK)
def get_student_id(student_id: int, request: Request, db: Session = Depends(get_db)):
    student = get_find_by_id(student_id, db)

    if student is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Không tìm thấy id sinh viên"
        )
    return ResponseAPI(
        statuscode=status.HTTP_200_OK,
        message="Đã lấy thành công!",
        data=student,
        error=None,
        path=request.url.path
    )

@router.post("/students", tags=["Students"], status_code=status.HTTP_201_CREATED)
def createstudent(student: inforstudent, request: Request, db: Session = Depends(get_db)):
    student = create_student(student.model_dump(), db)
    if student is None:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Lỗi request không hợp lệ"
        )
    return ResponseAPI(
        statuscode=status.HTTP_200_OK,
        message="Đã thêm thành công!",
        data={
            "full_name": student.full_name,
            "email": student.email,
            "major": student.major,
            "gpa": student.gpa
        },
        error=None,
        path=request.url.path
    )


@router.put("/students", tags=["Students"], status_code=status.HTTP_200_OK)
def createstudent(student_id: str ,student: inforstudent, request: Request, db: Session = Depends(get_db)):
    student_up = up_student(student_id, student.model_dump(), db)
    if student_up is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Không tìm thấy mã sinh viên"
        )
    return ResponseAPI(
        statuscode=status.HTTP_200_OK,
        message="Đã sửa thành công!",
        data=student_up,
        error=None,
        path=request.url.path
    )

@router.delete("/students", tags=["Students"], status_code=status.HTTP_200_OK)
def deletetudent(student_id: int ,student: inforstudent, request: Request, db: Session = Depends(get_db)):
    student_del = delete_student(student_id, student.model_dump(), db)
    if student_del is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Không tìm thấy mã sinh viên"
        )
    return ResponseAPI(
        statuscode=status.HTTP_200_OK,
        message="Đã sửa thành công!",
        data=None,
        error=None,
        path=request.url.path
    )
