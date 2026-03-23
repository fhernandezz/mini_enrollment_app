from src.ucr.ac.cr.models.student import Student

class StudentRepository:
    def __init__(self):
        self.__students = []

    def add_student(self, student) -> None:
        self.__students.append(student)

    def get_students(self) -> list:
        return self.__students

    def search_student_by_identifier(self, identifier :str) -> Student | None:
        for student in self.__students:
            if student.get_identifier() == identifier:
                return student
        return None

