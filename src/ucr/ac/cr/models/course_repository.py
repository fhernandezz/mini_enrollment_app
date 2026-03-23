from src.ucr.ac.cr.models.course import Course

class CourseRepository:
    def __init__(self):
        self.__courses = []

    def add_course(self, course) -> None:
        self.__courses.append(course)

    def get_courses(self) -> list:
        return self.__courses

    def search_course_by_code(self, code: str) -> Course | None:
        for course in self.__courses:
            if course.get_code() == code:
                return course
        return None