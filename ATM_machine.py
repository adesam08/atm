from cash_withdrawal_function import cash_withdraw
from cash_deposit import cash_deposit
from bank_data.bank_data_processing import load_bank_data
from card_checker import authenticator
from pin_checker import pin_checker
from balance_checker import balance_checker
from bank_data.save_bank_data import save_bank_data
from funds_transfer import funds_transfer
from change_pin_function import change_pin
cash_available = 500000.0

print("--Welcome to SAMTECH Bank--")

def atm_machine():
    bank_data = load_bank_data()
    acc_num = authenticator(bank_data)
    pin_checker(acc_num,bank_data)

    while True:
        print(" ")
        print(f"--Welcome, {bank_data[acc_num]['name']}")
        print(" ")
        print("Services to offer")
        print(" ")
        print("1. CASH WITHDRAWAL")
        print("2. CASH DEPOSIT")
        print("3. BALANCE INQUIRY")
        print("4. FUNDS TRANSFER ")
        print("5. CHANGE YOUR PIN")
        print("6. EXIT")
        print(" ")
        try:
            service = int(input("Select from 1-6:- "))
            user_balance = balance_checker(acc_num)

            if service == 1:
                new_balance,new_cash_available = cash_withdraw(acc_num, user_balance, cash_available)
                bank_data[acc_num]['balance'] = new_balance
                save_bank_data(bank_data)
                user_balance = new_cash_available
            elif service == 2:
                new_balance = cash_deposit(user_balance)
                bank_data[acc_num]['balance'] = new_balance
                save_bank_data(bank_data)
            elif service == 3:
                print(f"Balance: {user_balance}")
            elif service == 4:
                bank_data = funds_transfer(user_balance,acc_num)
                save_bank_data(bank_data)
            elif service == 5:
                new_pin = change_pin(acc_num,bank_data)
                save_bank_data(new_pin)
                
            elif service == 6:
                atm_machine()
            else:
                print(">>Invalid Response<<")
            

        except ValueError or TypeError:
            print(">>Invalid response<<")
            print(" ")
        
        
        

atm_machine()
