def authenticator(bank_data):
    acc_num = input("Your Account Number: ")
    if acc_num in bank_data:
        print(f"Name: {bank_data[acc_num]['name']}")
        return acc_num
    else:
        print("Account not found.")
        authenticator(bank_data)