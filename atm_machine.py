import json
import time
import pyttsx3

engine = pyttsx3.init()



def check_balance():
    try:
        print('To Check Balance, Please Enter Your Account Number')
        num = int(input('Account Number: '))
        with open('accounts.json', 'r') as f:
            accounts = json.load(f)
            for line in accounts:
                if line['account_number'] == num:
                    print(f"Your Balance is: {line['balance']}")
                    engine.say(f"Your Balance is: {line['balance']}")
                    engine.runAndWait()
                    return
    except ValueError:
        print("Invalid input. Please enter a valid account number.")
    except FileNotFoundError:
        print("Accounts file not found.")
        print("Please create an account first.")

def withdraw_cash():
    print('To Withdraw Cash, Please Enter Your Account Number')
    num = int(input('Account Number: '))
    with open('accounts.json', 'r') as f:
        accounts = json.load(f)
        for line in accounts:
            if line['account_number'] == num:
                print(f"Your Balance is: {line['balance']}")
                amount = float(input('Enter amount to withdraw: '))
                if amount > line['balance']:
                    print("Insufficient funds.")
                    return
                line['balance'] -= amount
                with open('accounts.json', 'w') as f:
                    json.dump(accounts, f, indent=4)
                    break
                print(f"You have withdrawn: {amount}")
                engine.say(f"You have withdrawn: {amount}")
                engine.runAndWait()
                return

def deposit_cash():
    print('To Deposit Cash, Please Enter Your Account Number')
    num = int(input('Account Number: '))
    with open('accounts.json', 'r') as f:
        accounts = json.load(f)
        for line in accounts:
            if line['account_number'] == num:
                print(f"Your Balance is: {line['balance']}")
                amount = float(input('Enter amount to deposit: '))
                line['balance'] += amount
                with open('accounts.json', 'w') as f:
                    json.dump(accounts, f, indent=4)
                    break
                print(f"You have deposited: {amount}")
                engine.say(f"You have deposited: {amount}")
                engine.runAndWait()
                return

def create_account():   
    name = input('Enter your name: ')
    account_number = int(input('Enter your desired account number: '))
    balance = float(input('Enter initial deposit amount: '))
    new_account = {
        'name': name,
        'account_number': account_number,
        'balance': balance
    }
    try:
        with open('accounts.json', 'r') as f:
            accounts = json.load(f)
    except FileNotFoundError:
        accounts = []
    accounts.append(new_account)
    with open('accounts.json', 'w') as f:
        json.dump(accounts, f, indent=4)
    print(f"Account created successfully for {name} with account number {account_number}.")
    engine.say(f"Account created successfully for {name} with account number {account_number}.")
    engine.runAndWait()

while True:
    try:
        print('UBA Bank AT Machine')
        print(f"Current timestamp: {time.time()}")
        print('1. Check Balance')
        print('2. Withdraw Cash')
        print('3. Deposit Cash')
        print('4. Create Account')
        print('5. exit')
        option = input('Select an option: ')
        if option == '1':
            check_balance()
        elif option == '2':
            withdraw_cash()
        elif option == '3':
            deposit_cash()
        elif option == '4':
            create_account()
        elif option == '5':
            print("Thank you for using UBA Bank AT Machine.")
            break
    except ValueError:
        print("Invalid input. Please enter a valid option.")

