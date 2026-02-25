from fastapi import HTTPException


class StudentService:

    def __init__(self, repo):
        self.repo = repo

    def create_student(self, name, email):
        if self.repo.get_by_email(email):
            raise HTTPException(400, "Email already registered")
        return self.repo.create(name, email)

    def get_student(self, student_id):
        student = self.repo.get_by_id(student_id)
        if not student:
            raise HTTPException(404, "Student not found")
        return student

    def get_all_students(self):
        return self.repo.get_all()
