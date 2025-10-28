def save_bank_data(bank_data):
    with open("bank_data/bank_data.txt","w") as f:
        for acc_num, info in bank_data.items():
            f.write(f"{acc_num},{info['name']},{info['balance']},{info['pin']}\n"),
        