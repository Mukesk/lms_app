from fastapi import APIRouter, Depends
from typing import List
from app.schemas.student_schema import StudentCreate, StudentResponse
from app.services.student_service import StudentService
from app.dependencies.dependencies import get_student_service

router = APIRouter()


@router.post("/students", response_model=StudentResponse, status_code=201)
def create_student(
    student: StudentCreate,
    service: StudentService = Depends(get_student_service)
):
    return service.create_student(student.name, student.email)


@router.get("/students", response_model=List[StudentResponse])
def get_students(
    service: StudentService = Depends(get_student_service)
):
    return service.get_all_students()
