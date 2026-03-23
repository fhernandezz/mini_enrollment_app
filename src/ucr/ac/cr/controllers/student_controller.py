from src.ucr.ac.cr.models.student import Student

class StudentController:
    def __init__(self, repo,view):
        self.repo_student = repo
        self.view = view

    def add_student(self):
        try:
            identifier, name, major = self.view.ask_student_data()

            if not identifier or identifier.strip() == "":
                raise ValueError("El ID no puede estar vacio")

            if not name or name.strip() == "":
                raise ValueError("El nombre no puede estar vacio")

            if not major or major.strip() == "":
                raise ValueError("La carrera no puede estar vacia")

            if self.repo_student.search_student_by_identifier(identifier):
                raise ValueError("Ya existe un estudiante con ese ID")

            student = Student(identifier, name, major)
            self.repo_student.add_student(student)
            self.view.message("Estudiante agregado correctamente")

        except ValueError as e:
            self.view.message(f"Error: {e}")

    def list_students(self):
        students_list =  self.repo_student.get_students()
        self.view.show_list(students_list)


