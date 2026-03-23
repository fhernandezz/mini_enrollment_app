class Course:
    def __init__(self, course_code, course_name, course_credits):
        self.__course_code = course_code
        self.__course_name = course_name
        self.__course_credits = course_credits

    def __str__(self):
        return f"{self.__course_code} - {self.__course_name} - {self.__course_credits}"

    def get_code(self):
        return self.__course_code