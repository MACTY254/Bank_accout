# This program generates patient records.
class Patient:
    def __init__(self, first, middle, last, address, city, state, zip_code, phone, em_name, em_phone):
        self.__first_name = first
        self.__middle_name = middle
        self.__last_name = last
        self.__address = address
        self.__city = city
        self.__state = state
        self.__zip_code = zip_code
        self.__phone_number = phone
        self.__emergency_contact_name = em_name
        self.__emergency_contact_phone = em_phone
    def get_first_name(self): return self.__first_name
    def get__middle_name(self): return self.__middle_name
    def get__last_name(self): return self.__last_name
    def get__address(self): return self.__address
    def get__city(self): return self.__city
    def get__state(self): return self.__state
    def get__zip_code(self): return self.__zip_code
    def get__phone_number(self): return self.__phone_number
    def get__emergency_contact_name(self): return self.__emergency_contact_name
    def get__emergency_contact_phone(self): return self.__emergency_contact_phone

# Mutators (Setters)
    def set_first_name(self, val): self.__first_name = val
    def set_address(self, val): self.__address = val
    
    
# This class represents patient procedures that have been performed to a patient.
class Procedure:
    def __init__(self, name, date, practitioner, charge):
        self.__name = name
        self.__date = date
        self.__practitioner = practitioner
        self.__charge = charge
    def get_name(self): return self.__name
    def get_date(self): return self.__date
    def get_practitioner(self): return self.__practitioner
    def get_charge(self): return self.__charge
# Mutators (Setters)
    def set_name(self, val): self.__name = val
    def set_charge(self, val): self.__charge = val
