#This program calculate the discounted price
initial_price=int(input("Enter the initial price: "))
discount=int(input("Enter the discount: "))
discounted_price=initial_price - initial_price*discount/100
print("The selling price is ",discounted_price)
