# Multi-Account Banking Application
class BankAccount:
    total_accounts = 0
    interest_rate = 0.05

    def __init__(self, account_number, name, balance=0):
        if not self.validate_account_number(account_number):
            raise ValueError("Invalid account number!")

        self._account_number = account_number
        self.name = name
        self.__balance = balance
        self.transaction_history = []

        BankAccount.total_accounts += 1

    # Deposit money
    def deposit(self, amount):
        if amount <= 0:
            print("Invalid deposit amount!")
        else:
            self.__balance += amount
            self.transaction_history.append("Deposited: " + str(amount))
            print("Deposit successful!")

    # Withdraw money
    def withdraw(self, amount):
        if amount <= 0:
            print("Invalid amount!")
        elif amount > self.__balance:
            print("Insufficient balance! Overdraft not allowed.")
        else:
            self.__balance -= amount
            self.transaction_history.append("Withdrawn: " + str(amount))
            print("Withdrawal successful!")

    # Transfer money
    def transfer(self, receiver, amount):
        if amount <= 0:
            print("Invalid transfer amount!")
        elif amount > self.__balance:
            print("Insufficient balance!")
        elif receiver == self:
            print("Cannot transfer to the same account!")
        else:
            self.__balance -= amount
            receiver.__balance += amount

            self.transaction_history.append(
                "Transferred: " + str(amount)
            )
            receiver.transaction_history.append(
                "Received: " + str(amount)
            )
            print("Transfer successful!")

    # Display balance
    def show_balance(self):
        print("Account Number:", self._account_number)
        print("Account Holder:", self.name)
        print("Balance:", self.__balance)

    # Display transaction history
    def show_history(self):
        print("\nTransaction History:")
        if not self.transaction_history:
            print("No transactions yet.")
        else:
            for transaction in self.transaction_history:
                print(transaction)

    # Class method
    @classmethod
    def update_interest_rate(cls, rate):
        if rate < 0:
            print("Invalid interest rate!")
        else:
            cls.interest_rate = rate
            print("Interest rate updated!")

    # Static method
    @staticmethod
    def validate_account_number(number):
        return str(number).isdigit() and len(str(number)) == 10


# Main program
accounts = {}

while True:
    print("\n===== BANK MANAGEMENT SYSTEM =====")
    print("1. Create Account")
    print("2. Deposit")
    print("3. Withdraw")
    print("4. Transfer")
    print("5. Check Balance")
    print("6. Transaction History")
    print("7. Update Interest Rate")
    print("8. Bank Information")
    print("9. Exit")

    try:
        choice = int(input("Enter your choice: "))
    except ValueError:
        print("Enter a valid choice!")
        continue

    if choice == 1:
        number = input("Enter 10-digit account number: ")

        if not BankAccount.validate_account_number(number):
            print("Invalid account number!")
        elif number in accounts:
            print("Account already exists!")
        else:
            name = input("Enter account holder name: ")
            try:
                balance = float(input("Enter opening balance: "))
                if balance < 0:
                    print("Balance cannot be negative!")
                else:
                    accounts[number] = BankAccount(number, name, balance)
                    print("Account created successfully!")
            except ValueError:
                print("Invalid balance!")

    elif choice == 2:
        number = input("Enter account number: ")
        if number in accounts:
            try:
                amount = float(input("Enter deposit amount: "))
                accounts[number].deposit(amount)
            except ValueError:
                print("Invalid amount!")
        else:
            print("Account not found!")

    elif choice == 3:
        number = input("Enter account number: ")
        if number in accounts:
            try:
                amount = float(input("Enter withdrawal amount: "))
                accounts[number].withdraw(amount)
            except ValueError:
                print("Invalid amount!")
        else:
            print("Account not found!")

    elif choice == 4:
        sender = input("Enter sender account: ")
        receiver = input("Enter receiver account: ")

        if sender in accounts and receiver in accounts:
            try:
                amount = float(input("Enter transfer amount: "))
                accounts[sender].transfer(accounts[receiver], amount)
            except ValueError:
                print("Invalid amount!")
        else:
            print("Account not found!")

    elif choice == 5:
        number = input("Enter account number: ")
        if number in accounts:
            accounts[number].show_balance()
        else:
            print("Account not found!")

    elif choice == 6:
        number = input("Enter account number: ")
        if number in accounts:
            accounts[number].show_history()
        else:
            print("Account not found!")

    elif choice == 7:
        try:
            rate = float(input("Enter new interest rate (%): "))
            BankAccount.update_interest_rate(rate)
        except ValueError:
            print("Invalid rate!")

    elif choice == 8:
        print("Total Accounts:", BankAccount.total_accounts)
        print("Bank Interest Rate:", BankAccount.interest_rate * 100, "%")

    elif choice == 9:
        print("Thank you for using our bank!")
        break

    else:
        print("Invalid choice!")
