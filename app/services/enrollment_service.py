from fastapi import HTTPException


class EnrollmentService:

    def __init__(self, enroll_repo, student_repo, course_repo):
        self.enroll_repo = enroll_repo
        self.student_repo = student_repo
        self.course_repo = course_repo

    def enroll(self, student_id, course_id):

        if not self.student_repo.get_by_id(student_id):
            raise HTTPException(404, "Student not found")

        if not self.course_repo.get_by_id(course_id):
            raise HTTPException(404, "Course not found")

        if self.enroll_repo.exists(student_id, course_id):
            raise HTTPException(400, "Already enrolled")

        return self.enroll_repo.create(student_id, course_id)

    def get_all(self):
        return self.enroll_repo.get_all()
