class Registration:
    def __init__(self, student, course, number , semester, schedule):
        self.__student = student
        self.__course = course
        self.__number = number
        self.__semester = semester
        self.__schedule = schedule

    def __str__(self):
        return (
            f"Student: {self.__student} - Course: {self.__course} - Number: {self.__number} - "
            f"Semester: {self.__semester} - Schedule: {self.__schedule}"
        )

    def get_student(self):
        return self.__student

    def get_course(self):
        return self.__course

    def get_number(self):
        return self.__number