from fastapi import FastAPI
from app.middleware.cors_middleware import add_cors_middleware
from app.controllers import student_controller, course_controller, enrollment_controller

app = FastAPI()
add_cors_middleware(app)
app.include_router(student_controller.router)
app.include_router(course_controller.router)
app.include_router(enrollment_controller.router)
