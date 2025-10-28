from bank_data.bank_data_processing import load_bank_data
from bank_data.save_bank_data import save_bank_data
bank_data = load_bank_data()
def funds_transfer(acc_balance,acc_num):
    recip_acc_num_input = input("Recipient's account number: ")
    if recip_acc_num_input in bank_data:
        print(f"Recipient Account Name: {bank_data[recip_acc_num_input]['name']}")
        amount = float(input("Transfer amount: "))
        if amount > acc_balance:
            print("Insufficient Fund")
            funds_transfer(acc_balance)
            return
        elif amount == 0:
            print("Invalid Input")
            funds_transfer(acc_balance)
        else:
            acc_balance = acc_balance - amount
            rec_balance = bank_data[recip_acc_num_input]['balance']
            rec_balance = rec_balance + amount
            bank_data[recip_acc_num_input]['balance'] = rec_balance
            bank_data[acc_num]['balance'] = acc_balance
            print("Transfer Successful")
            print(f"New balance: {acc_balance}")
            
            return bank_data
    else:
        print("Account not Found")
        funds_transfer()
