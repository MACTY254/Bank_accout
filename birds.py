#This program demonstrates two functions that have local variables with the same name
#call tne texas function
def main():
    texas()
#call the california function
    california()
#Def of texas function creates a local variable namedbirds
def texas():
    birds = 5000
    print(f"texas has {birds} birds")
#Def of california function it also creates a local variable named birds
def california():
    birds = 8000
    print(f"california has {birds} birds")
#Call the main function
main()

