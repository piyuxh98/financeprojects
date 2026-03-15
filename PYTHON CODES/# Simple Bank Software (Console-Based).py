# Simple Bank Software (Console-Based)
class Account:
    def __init__(self, name, acc_no):
        self.name = name
        self.acc_no = acc_no
        self.balance = 0

    def deposit(self, amount):
        self.balance += amount
        print(f"₹{amount} deposited. New balance: ₹{self.balance}")

    def withdraw(self, amount):
        if amount > self.balance:
            print("Insufficient funds!")
        else:
            self.balance -= amount
            print(f"₹{amount} withdrawn. New balance: ₹{self.balance}")

    def show_balance(self):
        print(f"Account Holder: {self.name}\nAccount No: {self.acc_no}\nBalance: ₹{self.balance}")

# Dictionary to hold all accounts
accounts = {}

def create_account():
    name = input("Enter account holder's name: ")
    acc_no = input("Enter account number: ")
    if acc_no in accounts:
        print("Account number already exists!")
    else:
        accounts[acc_no] = Account(name, acc_no)
        print("Account created successfully!")

def deposit():
    acc_no = input("Enter account number: ")
    if acc_no in accounts:
        amount = float(input("Enter amount to deposit: ₹"))
        accounts[acc_no].deposit(amount)
    else:
        print("Account not found!")

def withdraw():
    acc_no = input("Enter account number: ")
    if acc_no in accounts:
        amount = float(input("Enter amount to withdraw: ₹"))
        accounts[acc_no].withdraw(amount)
    else:
        print("Account not found!")

def check_balance():
    acc_no = input("Enter account number: ")
    if acc_no in accounts:
        accounts[acc_no].show_balance()
    else:
        print("Account not found!")

def transfer():
    from_acc = input("From Account Number: ")
    to_acc = input("To Account Number: ")
    amount = float(input("Amount to transfer: ₹"))
    if from_acc in accounts and to_acc in accounts:
        if accounts[from_acc].balance >= amount:
            accounts[from_acc].withdraw(amount)
            accounts[to_acc].deposit(amount)
            print("Transfer successful!")
        else:
            print("Insufficient funds!")
    else:
        print("One or both accounts not found!")

# Menu
def menu():
    while True:
        print("\n--- Simple Bank Software ---")
        print("1. Create Account")
        print("2. Deposit Money")
        print("3. Withdraw Money")
        print("4. Check Balance")
        print("5. Transfer Money")
        print("6. Exit")

        choice = input("Enter your choice: ")
        if choice == '1':
            create_account()
        elif choice == '2':
            deposit()
        elif choice == '3':
            withdraw()
        elif choice == '4':
            check_balance()
        elif choice == '5':
            transfer()
        elif choice == '6':
            print("Thank you for using our banking system.")
            break
        else:
            print("Invalid choice. Try again.")

menu()
