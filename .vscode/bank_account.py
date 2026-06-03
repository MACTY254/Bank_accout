# This program demonstrates the BankAccount class with the __str__ method added to it.
import bank_account_class
def main():
    # Get the starting balance.
    start_bal = float(input('Enter your starting balance: '))
    # Create a BankAccount object.
    savings = bank_account_class.BankAccount(start_bal)
    # Deposit the user's paycheck.
    pay = float(input('How much were you paid this week? '))
    print('I will deposit that into your account.')
    savings.deposit(pay)
    # Display the balance.
    print(savings)
    # Get the amount to withdraw.
    cash = float(input('How much would you like to withdraw? '))
    print('I will withdraw that from your account.')
    savings.withdraw(cash)
    # Display the balance.
    print(savings)
    balance = savings.get_balance()
    print(f'Your account balance is ${balance:,.2f}.')
# Call the main function.
if __name__ == '__main__':
    main()