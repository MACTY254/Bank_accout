#This program displays step by step instructions for dissembling an acme dryer
#The main function displays the program logic
def main():
    #Display the startup_message
    startup_message()
    input("Press enter to see step 1")
    #Display step 1
    step1()
    input("Press enter to see step 2")
    #Display step 2
    step2()
    input("Press enter to see step 3")
    #Display step 3
    step3()
    input("Press enter to see step 4")
    #Dislay step 4
    step4()
#The startup_mssage displays the program initial message on the screen
def startup_message():
    print("The program tells you how to dissassembe an ACME laundry dryer")
    print("There are four steps in the process")
    print()
#Step1 function displays the instructions
def step1():
    print("Step 1:Unplug the dryer and move it away from the wall ")
    print()
#Step2 function displays the instructions for step 2
def step2():
    print("Step 2:Remove the six screws at the back of the dryer")
    print()
#Step3 function displays instruction for step 3 
def step3():
    print("Step 3:Remove the back panel from the dryer")
    print()
#Step4 functions displays the instructions for step 4
def step4():
    print("Step 4:Pull the top of the dryer straight up")
#call the main function
main()


