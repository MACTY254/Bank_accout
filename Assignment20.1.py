#This program displays using a loop
#It shows odd numbers between 1  and 100
odd_numbers=[]
for number in range(1,101):
    if number % 2 != 0:
        print(number)    
        odd_numbers.append(number) 
print(odd_numbers)  