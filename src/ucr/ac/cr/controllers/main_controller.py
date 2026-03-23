class MainController:
    def __init__(self, student_controller, registration_controller, course_controller, view):
        self.student_controller = student_controller
        self.registration_controller = registration_controller
        self.course_controller = course_controller
        self.view = view

    def run(self):
        while True:
            self.view.show_menu()
            option = self.view.request_menu_option()

            match option:
                case 1:
                    self.student_controller.add_student()
                case 2:
                    self.course_controller.add_course()
                case 3:
                    self.registration_controller.add_registration()
                case 4:
                    self.student_controller.list_students()
                case 5:
                    self.course_controller.list_courses()
                case 6:
                    self.registration_controller.get_student_enrollments()
                case 7:
                    self.registration_controller.show_enrolled_courses_by_student()
                case 8:
                    self.registration_controller.get_student_course_count()
                case 9:
                    self.view.message("Exiting program...")
                    break
                case _:
                    self.view.message("Invalid option, try again")