#Check Balance
def check_bal(balance):

    print('Your balance is',balance)

#Deposit Money
def deposit_money(balance):

    deposit_amount = int(input('Enter amount: '))

    if deposit_amount <= 0:
        print('Enter a valid deposit amount')
        return balance
    balance = balance + deposit_amount
    print('Balance after deposit:',balance)
    return balance

#Withdraw Money
def withdraw_money(balance):

    amount = int(input('Enter withdraw amount: '))

    if amount <= 0:
        print('Enter a valid withdrawal amount')
        return balance

    if amount <= balance:
        balance = balance - amount
        print('Remaining balance:',balance)
    else:
        print('Insufficient balance')

    return balance

#user access
def user_login():

    user_pin = 1234
    balance = 10000

    #user authentication
    for i in range(3, 0, -1):

        pin_no = int(input('Enter your PIN number: '))

        if pin_no == user_pin:
            print('Login successful')
            break
        else:
            print('Incorrect PIN, Attempts remaining:',i-1)

    else:
        return 'Card Blocked'

    while True:
        print('1.Check Balance')
        print('2.Deposit Money')
        print('3.Withdraw Money')
        print('4.Exit')

        try:
            option = int(input('Enter option: '))
        except ValueError:
            print('Please enter numbers only')
            continue

        if option == 1:
            check_bal(balance)
        elif option == 2:
            balance = deposit_money(balance)
        elif option == 3:
            balance = withdraw_money(balance)
        elif option == 4:
            print('Thank you for using ATM...')
            break
        else:
            print('Invalid option')

user_login()