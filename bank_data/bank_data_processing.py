def load_bank_data():
    bank_data = {}
    try:
        with open("bank_data/bank_data.txt","r") as f:
            for line in f:
                acc_num, acc_name, user_balance, pin = line.strip().split(",")
                bank_data[acc_num] = {
                    'name' : acc_name ,
                    'balance' : float(user_balance),
                    'pin' : pin
                }
    except ValueError:
        print("Bank data does not exist")
    return bank_data