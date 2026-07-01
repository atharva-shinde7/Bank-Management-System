import json
from pathlib import Path
import random


accounts = "bank_accounts.json"
dummy_acc = {"account": []}

if Path(accounts).exists():
    with open(accounts, 'r') as f:
        content = f.read()
        if content:
            dummy_acc = json.loads(content)

def save():
    with open(accounts, 'w') as f:
        json.dump(dummy_acc, f, indent=4)


class BankAccount:

    def __init__(self):
        self.balance = 0

    def createAccount(self):
        name = input("Enter Account Name: ")
        self.balance = int(input("Enter amount: ₹ "))
        accNum = random.randint(60000, 100000)

        print("Account Details:")

        print(f"Name: {name}")
        print(f"Balance: {self.balance:.2f}")
        print(f"Account Number: {accNum}")

        dummy_acc['account'].append({
            "name": name,
            "account no": accNum,
            "balance": self.balance
        })
        save()
        print("Account Created Successfully.")


    def showAccount(self):
        accNum = int(input("Enter Account Number: "))
        
        for i in dummy_acc['account']:
            if i['account no'] == accNum:
                print("----ACOUNT DETAILS----")
                print(f"Account Name: {i['name']}")
                print(f"Account Number: {i['account no']}")
                print(f"Account Balance: {i['balance']}")
                self.balance = i['balance']
                return
        print("Account not found. Try again")

    
    def depositMoney(self):
        accNum = int(input("Enter account number: "))

        for i in dummy_acc['account']:
            if i['account no'] == accNum:
                amt = int(input("Enter amount to deposit: ₹ "))
                i['balance'] += amt
                self.balance = i['balance']
                save()
                print(f"Amount ₹{amt} deposited successfully.")
                print(f"Total Balance: {self.balance}")
                return
        print("Account not found.")

    
    def withdrawMoney(self):
        accNum = int(input("Enter Account Number: "))
        
        for i in dummy_acc['account']:
            if i['account no'] == accNum:
                print(f"Balance: {i['balance']}")
                amt = int(input("Enter amount to withdraw: "))
                if amt <= i['balance']:
                    i['balance'] -= amt
                    self.balance = i['balance']
                    save()
                    print(f"Amount of ₹{amt} withdrawn successfully.")
                    print(f"Total Balance: {self.balance}")
                else:
                    print("Amount should not be greater than current balance.")
                return
        print("Account not found.")


acc = BankAccount()

print("Press 1 to create account.")
print("Press 2 to show account.")
print("Press 3 to deposit money.")
print("Press 4 to withdraw money.")
print("Press 5 to exit.")


while True:
    choice = int(input("What do you want to do? "))

    if choice == 1:
        acc.createAccount()
    elif choice == 2:
        acc.showAccount()
    elif choice == 3:
        acc.depositMoney()
    elif choice == 4:
        acc.withdrawMoney()
    elif choice == 5:
        print("Thank you for using Bank Management")
        break
    else:
        print("Enter valid choice.")