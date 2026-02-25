from fastapi import Depends
from app.repositories.student_repository import StudentRepository
from app.repositories.course_repository import CourseRepository
from app.repositories.enrollment_repository import EnrollmentRepository
from app.services.student_service import StudentService
from app.services.course_service import CourseService
from app.services.enrollment_service import EnrollmentService


# Repository Providers
def get_student_repository():
    return StudentRepository()


def get_course_repository():
    return CourseRepository()


def get_enrollment_repository():
    return EnrollmentRepository()


# Service Providers
def get_student_service(
    repo: StudentRepository = Depends(get_student_repository)
):
    return StudentService(repo)


def get_course_service(
    repo: CourseRepository = Depends(get_course_repository)
):
    return CourseService(repo)


def get_enrollment_service(
    enroll_repo: EnrollmentRepository = Depends(get_enrollment_repository),
    student_repo: StudentRepository = Depends(get_student_repository),
    course_repo: CourseRepository = Depends(get_course_repository),
):
    return EnrollmentService(enroll_repo, student_repo, course_repo)
