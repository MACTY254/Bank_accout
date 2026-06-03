#This program holds employee data.
class Employee:
    # The __init__ method initializes the attributes.
    def __init__(self, name, id_number, department, title):
        self.__name = name
        self.__id_number = id_number
        self.__department = department
        self.__title = title
    # The set_name method sets the name attribute.
    def set_name(self, name):
        self.__name = name
    # The set_id_number method sets the id_number attribute.
    def set_id_number(self, id_number):
        self.__id_number = id_number
    # The set_department method sets the department attribute.
    def set_department(self, department):
        self.__department = department
    # The set_title method sets the title attribute.
    def set_title(self, title):
        self.__title = title
    # The get_name method returns the name attribute.
    def get_name(self):
        return self.__name
    # The get_id_number method returns the id_number attribute.
    def get_id_number(self):
        return self.__id_number
    # The get_department method returns the department attribute.
    def get_department(self):
        return self.__department
    # The get_title method returns the title attribute.
    def get_title(self):
        return self.__title

    