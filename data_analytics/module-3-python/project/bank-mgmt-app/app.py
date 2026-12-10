import json
import os

FILE="bank.json"

#load data in json
def load_data():
    if os.path.exists(FILE):
        with open(FILE,"r")as f:
            return json.load(f)
    return []

#save data to json
def save_data(data):
    with open(FILE,"w")as f:
        json.dump(data,f,indent=4)

#create function:
#create account function
def create_account():
    data=load_data()
    account_number=input("Enter account number:")
    if any(account["account_number"]==account_number for account in data):
        print("Account number already exists.")
        return
    name=input("Enter name:")
    balance=float(input("Enter initial balance:"))
    new_account={
        "account_number":account_number,
        "name":name,
        "balance":balance
    }
    data.append(new_account)
    save_data(data)
    print("Account created successfully.")

# view account function
def view_account():
    data=load_data()
    for account in data:
        print(account)

#deposit money function
def deposit_money():
    data=load_data()
    account_number=input("Enter account number:")
    for account in data:
        if account["account_number"]==account_number:
            amount=float(input("Enter amount to deposit:"))
            account["balance"]+=amount
            save_data(data)
            print("Amount deposited successfully.")
            return

#withdraw money function
def withdraw_money():
    data=load_data()
    account_number=input("Enter account number:")
    for account in data:
        if account["account_number"]==account_number:
            amount=float(input("Enter amount to withdraw:"))
            if account["balance"]>=amount:
                account["balance"]-=amount
                save_data(data)
                print("Amount withdrawn successfully.")
            else:
                print("Insufficient balance.")
            return

#search account function
def search_account():
    data=load_data()
    account_number=input("Enter account number:")
    for account in data:
        if account["account_number"]==account_number:
            print(account)
            return
    print("Account not found.")
#delete account function
def delete_account():
    data=load_data()
    account_number=input("Enter account number:")
    for i, account in enumerate(data):
        if account["account_number"]==account_number:
            del data[i]
            save_data(data)
            print("Account deleted successfully.")
            return
    print("Account not found.")

#choice based :
while True:
    print("===============================")
    print("===Bank Management Application===")
    print("===============================")
    print("1. Create Account")
    print("2. view Account")
    print("3. Deposit Money")
    print("4. Withdraw Money")
    print("5. Search Account")
    print("6. Delete Account")
    print("7. Exit")

    choice=int(input("enter your choice"))

    if choice==1:
        create_account()
    elif choice==2:
        view_account()
    elif choice==3:
        deposit_money()
    elif choice==4:
        withdraw_money()
    elif choice==5:
        search_account()
    elif choice==6:
        delete_account()
    elif choice==7:
        print("Thank you for using the Bank Management Application.")
        break
