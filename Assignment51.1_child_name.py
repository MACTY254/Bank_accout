#This program generates random name for a baby in hospital
import random
def generate_child_name():
    names = ["Elizabeth", "Mark", "Tom", "Kim", "Winnie", "Gerry", "Max", "Kimberly", "John", "Vince", "Cliff", "James", "Juliet", "Mercy", "Johanes", "Josphat", "Branice", "Cephas", "Bramwel", "Risper", "Joyce", "Janice", "Taji", "Jeff", "Naomi"]
    #Pick two names in the list
    first_name = random.choice(names)
    last_name = random.choice(names)
    #Make sure the first and last name are not the same
    while first_name == last_name:
        last_name = random.choice(names)
    #Concatinates the names
    child_name = first_name + " " + last_name
    return child_name
    
#Call the main function
if __name__ == "__main__":
    for i in range(5):
        child_name = generate_child_name()
        print(child_name)
    


