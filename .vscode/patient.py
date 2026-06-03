from patientclass import Patient
from patientclass import Procedure
def main():
    #Initalize the patient
    my_patient = Patient('James', 'Earl', 'Jones', '123 Main St', 'Anytown', 'NY', '12345', '555-123-4567', 'John Doe', '555-987-6543')
    # initialize the procedure
    proc1 = Procedure('Physical Exam', '03/15/2024', 'Dr. Adams', 250.00)
    proc2 = Procedure('X-ray', '03/15/2024', 'Dr. Adams', 500.00)
    proc3 = Procedure('Blood Test', '03/15/2024', 'Dr. Adams', 200.00)

    # display patient information
    print('-----Patient Information------:')
    print(f'Name: {my_patient.get_first_name()} {my_patient.get__middle_name()} {my_patient.get__last_name()}')
    print(f'Address: {my_patient.get__address()}, {my_patient.get__city()}, {my_patient.get__state()} {my_patient.get__zip_code()}')
    print(f'Phone: {my_patient.get__phone_number()}')
    print(f'Emergency Contact: {my_patient.get__emergency_contact_name()} - {my_patient.get__emergency_contact_phone()}')
    # display procedure information 
    print('\nProcedures:')
    print(f'{proc1.get_name()} on {proc1.get_date()} by {proc1.get_practitioner()} - Charge: ${proc1.get_charge():,.2f}')
    print(f'{proc2.get_name()} on {proc2.get_date()} by {proc2.get_practitioner()} - Charge: ${proc2.get_charge():,.2f}')
    print(f'{proc3.get_name()} on {proc3.get_date()} by {proc3.get_practitioner()} - Charge: ${proc3.get_charge():,.2f}')
    print(f'\nTotal Charges are: ${calculate_total_charge([proc1, proc2, proc3]):,.2f}')
    
    
def calculate_total_charge(procedures):
    total = sum(proc.get_charge() for proc in procedures)
    '''for proc in procedures:
    
        total += proc.get_charge()
        '''
    return total
    


    
if __name__ == '__main__':  
    main()