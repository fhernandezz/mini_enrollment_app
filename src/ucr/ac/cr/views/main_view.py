from importlib.resources import read_text
from sys import int_info
from src.ucr.ac.cr.models.course import Course

class View:
    def show_menu(self):
        print(
            "1. Add student\n"
            "2. Add course\n"
            "3. Enroll student\n"
            "4. List students\n"
            "5. List courses\n"
            "6. View student enrollments\n"
            "7. View student courses\n"
            "8. View student course count\n"
            "9. Exit"
        )

    def ask_student_data(self) -> tuple:
        identifier = input("Enter your ID: ")
        name = input("Enter your name: ")
        major = input("Enter your major: ")

        return identifier,name,major

    def message(self, txt: str) -> str:
        print(f"[INFORMATION]: {txt}")

    def show_list(self, data: list) -> None:
        if not list:
            print("There are no registered items: ")

        for element in data:
            print(element)

    def ask_course_data(self) -> tuple:
        code = input("Enter the course code: ")
        name = input("Enter the course name: ")
        credits = input("Enter the course credits: ")

        return code,name, credits

    def ask_registration_data(self):
        identifier = input("Enter the student ID: ")
        code = input("Enter the course code: ")
        number = input("Enter enrollment number: ")
        semester = input("Enter semester: ")

        # tuple for the schedule (day, "course start time - course end time")

        day = input("Enter course days: ")
        start_time = input("Enter start time: ")
        end_time = input("Enter end time: ")

        schedule = (day, f"{start_time} - {end_time}")

        return identifier, code, number, semester, schedule

        return identifier,code

    def request_menu_option(self):
        return int(input("Select an option: "))

    def request_student_id(self):
        return input("Enter the student ID view enrollments: ")