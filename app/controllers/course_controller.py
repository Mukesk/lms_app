from fastapi import APIRouter, Depends
from typing import List
from app.schemas.course_schema import CourseCreate, CourseResponse
from app.services.course_service import CourseService
from app.dependencies.dependencies import get_course_service

router = APIRouter()


@router.post("/courses", response_model=CourseResponse, status_code=201)
def create_course(
    course: CourseCreate,
    service: CourseService = Depends(get_course_service)
):
    return service.create_course(course.title, course.duration)


@router.get("/courses", response_model=List[CourseResponse])
def get_courses(
    service: CourseService = Depends(get_course_service)
):
    return service.get_all_courses()
