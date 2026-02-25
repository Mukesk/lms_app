from app.core.db import db


class EnrollmentRepository:

    def create(self, student_id, course_id):
        enrollment = {
            "id": db.enrollment_id_counter,
            "student_id": student_id,
            "course_id": course_id
        }
        db.enrollments.append(enrollment)
        db.enrollment_id_counter += 1
        return enrollment

    def get_all(self):
        return db.enrollments

    def exists(self, student_id, course_id):
        return any(
            e for e in db.enrollments
            if e["student_id"] == student_id and e["course_id"] == course_id
        )
