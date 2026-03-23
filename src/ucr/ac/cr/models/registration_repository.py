from src.ucr.ac.cr.models.registration import Registration
from src.ucr.ac.cr.models.course import Course

class RegistrationRepository:
    def __init__(self):
        self.__enrollments = []
        self.__enrollment_by_student = {}

    def add_enrollment(self, enrollment: Registration) -> None:
        self.__enrollments.append(enrollment)
        student_identifier = enrollment.get_student().get_identifier()

        if student_identifier not in self.__enrollment_by_student:
            self.__enrollment_by_student[student_identifier] = []

        self.__enrollment_by_student[student_identifier].append(enrollment)

    def get_enrollment_per_student(self, student_identifier: str) -> list:
        return self.__enrollment_by_student.get(student_identifier, [])

    def get_enrollments(self) -> list:
        return self.__enrollments

    def enrolled_course_count(self, student_identifier):
        return len(self.__enrollment_by_student.get(student_identifier, []))

    def enrolled_course_by_student(self, student_identifier :str) -> list:
        if student_identifier not in self.__enrollment_by_student:
            raise KeyError("Student not found")
        found_enrollment:list[Registration]= self.__enrollment_by_student.get(student_identifier)

        courses_list: list[Course] = []

        for enrollment in found_enrollment:
            courses_list.append(enrollment.get_course())
        return courses_list

    def search_enrollment_by_number(self, number: str) -> bool:
        for enrollment in self.__enrollments:
            if enrollment.get_number() == number:
                return True
        return False