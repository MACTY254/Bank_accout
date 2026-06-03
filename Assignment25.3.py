def main():
    #Ask how many tickets were sold for each class
    class_A_tickets = int(input("Enter number of tickets sold in class a:  "))
    class_B_tickets = int(input("Enter number of tickets sold in class b: "))
    class_C_tickets = int(input("Enter number of tickets soldin class c:  "))
    #Price per class
    class_A = 2000
    class_B = 1500
    class_C = 1000
    total_income = (class_A_tickets * class_A) + (class_B_tickets * class_B) + (class_C_tickets * class_C)
    print("The total income from ticket sales is ",total_income)
main()