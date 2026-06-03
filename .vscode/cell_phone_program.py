# This program manages phone inventory.
from cell_phone import CellPhone
def main():
    manufact = input('Enter the manufacturer: ')
    model = input('Enter the model number:')
    price = float(input('Enter the retail price: '))
    phone = CellPhone(manufact, model, price)
    # Get details of the phone.
    print('Here is the data you entered:')
    print(f'Manufacturer: {phone.get_manufact()}') 
    print(f'Model: {phone.get_model()}')
    print(f'Retail Price: ${phone.get_retail_price():,.2f}')
# Call the main function.
if __name__ == '__main__':
    main()
    
