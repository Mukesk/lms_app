from app.core.db import db


class StudentRepository:

    def create(self, name, email):
        student = {
            "id": db.student_id_counter,
            "name": name,
            "email": email
        }
        db.students.append(student)
        db.student_id_counter += 1
        return student

    def get_by_id(self, student_id):
        return next((s for s in db.students if s["id"] == student_id), None)

    def get_by_email(self, email):
        return next((s for s in db.students if s["email"] == email), None)

    def get_all(self):
        return db.students
