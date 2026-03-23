from src.ucr.ac.cr.models.registration import Registration

class RegistrationController:
    def __init__(self, registration_repo, student_repo, course_repo, main_view):
        self.view = main_view
        self.repo_registration = registration_repo
        self.student_repo = student_repo
        self.course_repo = course_repo

    def add_registration(self):
        try:
            self.view.show_list(self.student_repo.get_students())
            self.view.show_list(self.course_repo.get_courses())

            identifier, code, number, semester, schedule = self.view.ask_registration_data()

            student = self.student_repo.search_student_by_identifier(identifier)
            course = self.course_repo.search_course_by_code(code)

            if not identifier or identifier.strip() == "":
                raise ValueError("The ID can't be empty")

            if not code or code.strip() == "":
                raise ValueError("Course code can't be empty")

            if not student:
                raise ValueError("No existe un estudiante con ese ID")

            if self.repo_registration.search_enrollment_by_number(number):
                raise ValueError("Ya existe una matricula con ese numero")

            if not course:
                raise ValueError("No existe un curso con ese codigo")

            new_registration = Registration(student, course, number, semester, schedule)

            self.repo_registration.add_enrollment(new_registration)

            self.view.message("Matricula agregada correctamente")
        except ValueError as e:
            self.view.message(f"Error:{e}")

    def list_registrations(self):
        registrations_list = self.repo_registration.get_enrollments()
        self.view.show_list(registrations_list)

    def get_student_enrollments(self):
        student_identifier = self.view.request_student_id()
        try:
            if not student_identifier or student_identifier.strip() == "":
                raise ValueError("El ID no puede estar vacio")

            enrollments = self.repo_registration.get_enrollment_per_student(student_identifier)

            if not self.student_repo.search_student_by_identifier:
                raise ValueError("Estudiante no encontrado")

            self.view.show_list(enrollments)
        except ValueError as e:
            self.view.message(f"Error: {e}")

    def show_enrolled_courses_by_student(self):
        student_identifier = self.view.request_student_id()
        try:
            if not student_identifier or student_identifier.strip() == "":
                raise ValueError("El ID no puede estar vacio")

            course_list = self.repo_registration.enrolled_course_by_student(student_identifier)
            self.view.show_list(course_list)
        except ValueError as e:
            self.view.message(f"Error: {e}")

    def get_student_course_count(self):
        student_identifier = self.view.request_student_id()
        try:
            if not student_identifier or student_identifier.strip() == "":
                raise ValueError("El ID no puede estar vacio")

            course_count = self.repo_registration.enrolled_course_count(student_identifier)

            if not course_count:
                raise ValueError("El ID indicado no existe y por lo tanto no tiene cursos "
                "matriculados")

            self.view.message(f"El usuario indicado tiene: {course_count} cursos matriculados")
        except ValueError as e:
            self.view.message(f"Error: {e}")






