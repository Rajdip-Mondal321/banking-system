class BankAccount:
    def __init__(self, acc_no, name, acc_type, pin, balance):
        self.acc_no = acc_no
        self.name = name
        self.acc_type = acc_type
        self.pin = pin
        self.balance = float(balance)
        self.history = [f"Account created with initial balance: ₹{self.balance:.2f}"]
        print("Account created successfully!")

    def display_account(self):
        print(f"\n--- Account Details ---\nAcc No: {self.acc_no}\nName: {self.name}\nType: {self.acc_type}")

    def deposit(self):
        amount = float(input("Enter Deposit Amount: "))
        if amount > 0:
            self.balance += amount
            self.history.append(f"Deposited: ₹{amount:.2f}")
            print(f"₹{amount:.2f} deposited successfully.")
        else:
            print("Invalid deposit amount.")

    def withdraw(self):
        amount = float(input("Enter Withdraw Amount: "))
        if int(input("Enter ATM PIN: ")) != self.pin:
            return print("Incorrect ATM PIN!")
        if 0 < amount <= self.balance:
            self.balance -= amount
            self.history.append(f"Withdrew: ₹{amount:.2f}")
            print(f"Please collect your cash: ₹{amount:.2f}")
        else:
            print("Insufficient balance or invalid amount.")

    def check_balance(self):
        print(f"Current Balance: ₹{self.balance:.2f}")

    def change_pin(self):
        if int(input("Enter Old PIN: ")) == self.pin:
            self.pin = int(input("Enter New PIN: "))
            self.history.append("ATM PIN changed.")
            print("PIN changed successfully!")
        else:
            print("Incorrect old PIN!")

    def transaction_history(self):
        print("\n--- Transaction History ---")
        print("\n".join(self.history) if self.history else "No transactions yet.")


def main():
    print("===== Account Creation =====")
    account = BankAccount(
        int(input("Enter Account Number: ")),
        input("Enter Account Holder Name: "),
        input("Enter Account Type (Savings/Current): "),
        int(input("Create ATM PIN: ")),
        float(input("Enter Initial Balance: "))
    )

    # Dictionary acts as a highly efficient switch-case substitute
    menu_options = {
        1: account.display_account,
        2: account.deposit,
        3: account.withdraw,
        4: account.check_balance,
        5: account.change_pin,
        6: account.transaction_history
    }

    while True:
        print("\n===== MUSTAK RESERVE BANK =====\n1. Display Account\n2. Deposit\n3. Withdraw\n4. Check Balance\n5. Change ATM PIN\n6. Transaction History\n7. Exit")
        try:
            choice = int(input("Enter Choice: "))
            if choice == 7:
                print("Thank You for Banking with Mustak Reserve Bank.")
                break
            # Executes the mapped function directly, or defaults to an error message
            menu_options.get(choice, lambda: print("Invalid Choice."))()
        except ValueError:
            print("Please enter a valid numeric input.")

if __name__ == "__main__":
    main()