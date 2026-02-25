from app.core.db import db


class CourseRepository:

    def create(self, title, duration):
        course = {
            "id": db.course_id_counter,
            "title": title,
            "duration": duration
        }
        db.courses.append(course)
        db.course_id_counter += 1
        return course

    def get_by_id(self, course_id):
        return next((c for c in db.courses if c["id"] == course_id), None)

    def get_all(self):
        return db.courses
