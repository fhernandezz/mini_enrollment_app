class Student:
    def __init__(self, identifier, name, major):
        self.__identifier = identifier
        self.__name = name
        self.__major = major

    def __str__(self):
        return f"{self.__identifier} - {self.__name} - {self.__major}"

    def get_identifier(self):
        return self.__identifier