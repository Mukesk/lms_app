from fastapi import APIRouter, Depends
from typing import List
from app.schemas.enrollment_schema import EnrollmentCreate, EnrollmentResponse
from app.services.enrollment_service import EnrollmentService
from app.dependencies.dependencies import get_enrollment_service

router = APIRouter()


@router.post("/enrollments", response_model=EnrollmentResponse, status_code=201)
def enroll(
    data: EnrollmentCreate,
    service: EnrollmentService = Depends(get_enrollment_service)
):
    return service.enroll(data.student_id, data.course_id)


@router.get("/enrollments", response_model=List[EnrollmentResponse])
def get_enrollments(
    service: EnrollmentService = Depends(get_enrollment_service)
):
    return service.get_all()
