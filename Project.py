# ATM Simulation Project (Python)

account = {
    "pin": 1234,
    "balance": 10000
}

# Check Balance
def check_balance():
    print(f"\nCurrent Balance: ₹{account['balance']}")

# Deposit Money
def deposit(amount):
    account["balance"] += amount
    print(f"₹{amount} deposited successfully.")
    print(f"Updated Balance: ₹{account['balance']}")

# Withdraw Money
def withdraw(amount):
    if amount > account["balance"]:
        print("Insufficient Balance!")
    else:
        account["balance"] -= amount
        print(f"₹{amount} withdrawn successfully.")
        print(f"Remaining Balance: ₹{account['balance']}")

# Change PIN
def change_pin():
    old_pin = int(input("Enter Current PIN: "))

    if old_pin == account["pin"]:
        new_pin = int(input("Enter New PIN: "))
        account["pin"] = new_pin
        print("PIN Changed Successfully!")
    else:
        print("Incorrect PIN!")

# Mini Statement
def mini_statement():
    print("\n----- MINI STATEMENT -----")
    print(f"Account Balance : ₹{account['balance']}")
    print("--------------------------")

# Login Function
def login():
    attempts = 3

    while attempts > 0:
        pin = int(input("Enter ATM PIN: "))

        if pin == account["pin"]:
            print("\nLogin Successful!")
            return True
        else:
            attempts -= 1
            print(f"Incorrect PIN! Attempts Left: {attempts}")

    return False


# Main Program
print("===== WELCOME TO PYTHON ATM =====")

if login():

    while True:

        print("\n===== ATM MENU =====")
        print("1. Check Balance")
        print("2. Deposit Money")
        print("3. Withdraw Money")
        print("4. Change PIN")
        print("5. Mini Statement")
        print("6. Exit")

        choice = int(input("Enter Choice: "))
        match choice:

            case 1:
                check_balance()

            case 2:
                amount = float(input("Enter Amount to Deposit: ₹"))
                if amount <= 0:
                    print("Invalid Amount!")
                    continue
                deposit(amount)

            case 3:
                amount = float(input("Enter Amount to Withdraw: ₹"))
                if amount <= 0:
                    print("Invalid Amount!")
                    continue
                withdraw(amount)

            case 4:
                change_pin()

            case 5:
                mini_statement()

            case 6:
                print("Thank You For Using Python ATM!")
                break

            case _:
                print("Invalid Choice!")
else:
    print("ATM Blocked! Too Many Incorrect Attempts.")