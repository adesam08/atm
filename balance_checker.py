from bank_data.bank_data_processing import load_bank_data
def balance_checker(acc_num):
    balance = load_bank_data()[acc_num]['balance']
    return balance