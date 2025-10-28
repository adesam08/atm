
def cash_deposit(acc_balance):
    intended_deposit = int(input("Deposit Amount:- "))
    if intended_deposit == 0:
        print("Invalid Input")
    else:
        acc_balance = acc_balance + intended_deposit
        print("Deposit Successful")
        print(f"Your new balance is:- {acc_balance}")
        return acc_balance