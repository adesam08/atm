from pin_checker import pin_checker
from bank_data.bank_data_processing import load_bank_data
from bank_data.save_bank_data import save_bank_data
bank_data = load_bank_data()

def change_pin(acc_num,bank_data):
    pin_checker(acc_num,bank_data)
    def pin_creator():
        new_pin = input("Enter your new pin: ")
        if new_pin == bank_data[acc_num]['pin']:
            print("Input a new PIN")
            pin_creator()
        else:
            bank_data[acc_num]['pin'] = new_pin
            print("Change of PIN successful")
            return bank_data
    pin_creator()
