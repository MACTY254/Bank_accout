'''
this program will show the steps of withdrawing with mpesa
step 1:open simtool kit
step 2:choose mpesa from simtool kit
step 3:select withdrawal
step 4:select withdrawal from agent or atm
step 5:enter agent number
step 6:enter store number
step 7:enter amount to withdraw
step 8:enter mpesa pin
step 9:wait for confirmation message
'''
#Create a file to store balance
BALANCE  = open("mpesa_balance.txt",'w')
PIN = 4456
AGENT_NUMBER = 87680
STORE_NUMBER = 10090
def send_money():
    phone_number = input("Enter phone number\t")
    amount = int(input("Enter amount\t"))
    check_pin()
    global BALANCE
    if amount >  BALANCE:
        print("Sorry,insuffient funds")
        return None
    else:
        BALANCE -= amount
        message = f"You have send {amount} to {phone_number} your balance is {BALANCE}"
        print(message)
    return None
            
def withdraw_cash():
    global PIN, AGENT_NUMBER, STORE_NUMBER, BALANCE
    agent_number = int(input("Enter agent number:\t"))
    store_number = int(input("Enter store number:\t"))
    amount = int(input("Enter amount:\t"))
    
    if agent_number == AGENT_NUMBER and store_number == STORE_NUMBER:
        check_pin()
        if amount > BALANCE:
            print("Sorry! you have insufficient balance. Please try again")
            withdraw_cash()
        else:
            BALANCE -= amount
            print(f"You have withdrawn {amount} and your balance is {BALANCE}")
    else:
        print("Wrong agent number or store number")



def buy_airtime():
    selection = int(input("Select 1 for your phone 2 for other phone\t"))
    if selection == 1:
        amount = int(input("Enter the  amount of airtime you want to purchase\t"))
        check_pin()
        global BALANCE 
        BALANCE -= amount
        print(f"You have bought airtime worth amount {amount} and your mpesa balance is {BALANCE}")
    elif selection == 2:
        number = input("Enter the phone number of one to send airtime\t")
        amount = int(input("Enter the amount of airtime you want to purchase"))
        check_pin()
        BALANCE += amount
        print(f"You have bought airtime worth {amount} for this number {number} and your balance is {BALANCE}")
    else:
        print("Wrong selection ,please try again")
        buy_airtime()
def deposit():
    amount = int (input("Enter amount to be deposited\t"))
    check_pin()
    balance = open("mpesa_balance.txt",'w')
    balance_amount = open("mpesa_balance.txt",'r')
    balance_amount = balance_amount.readline()
    if balance_amount == "":
        balance.write(str(amount))
    else:
        total_deposit = int(balance_amount) + amount
        balance.write(str(total_deposit))
    balance.close()
        
    
def loans_savings():
    pass
def lipa_mpesa():
    pass
def my_account():
    pass
def check_pin():
    global PIN
    pin = int(input("Enter your PIN:\t"))
    if pin == PIN:
        return True
    else:
        print("Wrong Pin. Please re-enter your pin")
        check_pin()
#display mpesa menu
print("select an option that you prefer eg 1.safaricom+,2.mpesa")
print("1.safaricom+")
print("2.mpesa")
selection=int(input("enter your choice"))

if selection == 1:
    print("1.my account")
    print("2.m-banking services")
    selection=int(input("enter your choice"))
else:
    print("1.send money")
    print("2.withdraw cash")
    print("3.buy airtime")
    print("4.loans and savings")
    print("5.lipa na m-pesa")
    print("6.my account")
    print("7.deposit money")

    selection=int(input("enter your choice"))
    if selection==1:
        print("You have selected send money")
        send_money()
    elif selection==2:
        print("You have selected withdraw cash")
        withdraw_cash()
    elif selection==3:
        print("You have selected buy airtime")
        buy_airtime()

    elif selection==4:
        print("You have selected loans and savings")
    elif selection==5:
        print("You have selected lipa na mpesa")  
    elif selection==6:
        print("You have selected my account")  
    elif selection == 7:
        print("You have selected deposit")
        deposit()

    else:
        print("Wrong selection")
        selection=int(input("Enter your choice"))





