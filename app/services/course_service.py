from fastapi import HTTPException


class CourseService:

    def __init__(self, repo):
        self.repo = repo

    def create_course(self, title, duration):
        return self.repo.create(title, duration)

    def get_course(self, course_id):
        course = self.repo.get_by_id(course_id)
        if not course:
            raise HTTPException(404, "Course not found")
        return course

    def get_all_courses(self):
        return self.repo.get_all()
