from src.ucr.ac.cr.views.main_view import View
from src.ucr.ac.cr.controllers.student_controller import StudentController
from src.ucr.ac.cr.controllers.course_controller import CourseController
from src.ucr.ac.cr.controllers.registration_controller import RegistrationController
from src.ucr.ac.cr.controllers.main_controller import MainController
from src.ucr.ac.cr.models.student_repository import StudentRepository
from src.ucr.ac.cr.models.course_repository import CourseRepository
from src.ucr.ac.cr.models.registration_repository import RegistrationRepository

def main():
    student_repository = StudentRepository()
    course_repository = CourseRepository()
    registration_repository = RegistrationRepository()
    view = View()

    student_controller = StudentController(student_repository, view)
    course_controller = CourseController(course_repository,view)

    registration_controller = RegistrationController(
        registration_repository,student_repository, course_repository,view)

    main_controller = MainController(
        student_controller,
        registration_controller,
        course_controller,
        view
    )

    main_controller.run()

if __name__ == "__main__":
    main()