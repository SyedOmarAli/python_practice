all_accounts = []
import random
def open_account():
    """
    Input: title account, cnic,contact
    This function will open an account in the bank."""
    
    account_title = input("Account Title: ")
    cnic = input("CNIC: ")
    contact = input("Contact Number: ")
    initial_deposit = int(input("Initial Deposit: "))
    account_number = random.randint(10000, 99999)
    account = {'title': account_title,
              'CNIC': cnic,
              'Contact': contact,
              'Balance': initial_deposit,
              'account_number': account_number}
    all_accounts.append(account)
    print("Your Account has been opened")
    print(f"Your account title is {account['title']} and your account number is {account['account_number']}")

def cash_deposit(acc_num, amount):
    if amount > 0:
        for acc  in all_accounts:
            if acc['account_number']== acc_num:
                acc['Balance']+= amount
                print("Amount deposited Successfully")
                break
        else:
            print("Invalid Account Number")
    else:
        print("Invalid Amount")

def check_balance(acc_num):
    for acc  in all_accounts:
            if acc['account_number']== acc_num:
                print(f"Your account balance is Rs: {acc['Balance']}")
                break
    else:
        print("Invalid Account Number")

def cash_withdrawl(acc_num, amount):
    for acc  in all_accounts:
            if (acc['account_number']== acc_num) and (acc['Balance'] >= amount):
                acc['Balance']-= amount
                print(f"Here is your amount Rs: {amount}")
                break
    else:
        print("Invalid Account Number / or Insufficient Balance")

def close_account(acc_num):
    for i,acc  in enumerate(all_accounts):
            if acc['account_number']== acc_num:
                print(f"Here is your amount {acc['Balance']}")
                acc['Balance'] = 0
                del all_accounts[i]
                print("Your account closed Successfully!")
                break
    else:
        print("Invalid Account Number")

def transfer_amount(from_account, amount, to_account):
    for from_acc in all_accounts:
        if from_acc['account_number']==from_account:
            for to_acc in all_accounts:
                if to_acc['account_number']==to_account:
                    break