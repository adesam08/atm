from pin_checker import pin_checker
from bank_data.bank_data_processing import load_bank_data

def cash_withdraw(acc_num,acc_balance,atm_cash_available):
    withdraw_amount = input("Enter your withdraw amount: ")
    if withdraw_amount.isdigit():
        withdraw_amount = int(withdraw_amount)
        if withdraw_amount%1000 == 0 or withdraw_amount%500 == 0 :
            if withdraw_amount <= acc_balance:
                if withdraw_amount <= atm_cash_available:
                    if pin_checker(acc_num, load_bank_data()) == True:
                        print("Transaction Successful")
                        acc_balance = acc_balance - withdraw_amount
                        atm_cash_available = atm_cash_available - withdraw_amount
                        print(f"New balance: {acc_balance}")
                        return acc_balance,atm_cash_available
                else:
                    print("ATM cannot dispense")
            else:
                print("Insufficient Balance")
                cash_withdraw(acc_balance,atm_cash_available)
        else:
            print(">>Input a valid denomination<<")
            cash_withdraw(acc_num,acc_balance,atm_cash_available)
    else:
        print("Invalid Input")
        cash_withdraw(acc_num,acc_balance,atm_cash_available)
        
        



