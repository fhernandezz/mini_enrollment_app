from src.ucr.ac.cr.models.course import Course

class CourseController:
    def __init__(self, repo,view):
        self.repo_courses = repo
        self.view = view

    def add_course(self):
        code, name, credits = self.view.ask_course_data()
        try:
            if not code or code.strip().upper() == "":
                raise ValueError("El ID no puede estar vacio")

            if not name or name.strip().upper() == "":
                raise ValueError("El nombre no puede estar vacio")

            if not credits or credits.strip() == "":
                raise ValueError("Los creditos no pueden estar vacios")

            parsed_credits = int(credits)

            if self.repo_courses.search_course_by_code(code):
                raise ValueError("Ya existe un curso con ese codigo")

            course = Course(code,name, parsed_credits)
            self.repo_courses.add_course(course)
            self.view.message("Curso agregado correctamente")
        except ValueError as e:
            self.view.message(f"Error: {e}")

    def list_courses(self):
        courses_list = self.repo_courses.get_courses()
        self.view.show_list(courses_list)
