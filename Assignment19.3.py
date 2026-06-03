#Ask the user to enter the password
#if password == mypassword,you have entered the correct password
#esle you have entered the wrong password,please try again
my_password ="123"
#loop until the correct password is entered
password =input("Enter your password\t")
while password != my_password:
    #Ask the user to enter the password
    print("Wrong password:please try again")
    password =input("Enter your password\t")
    #Check if the password entered is correct
print("You have entered the correct password")
        