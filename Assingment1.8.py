'''
This program requests input of day temperature 
if temperature is less than 16 it recomends wearing a jacket
'''
temperature=int(input("Enter he value of todays temperature"))
if temperature<16:
   print("please waer a jacket,its cold")
else:
   print("its warm today")