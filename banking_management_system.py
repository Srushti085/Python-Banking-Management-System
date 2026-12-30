class BankAccount:
    def __init__(self, name, account_number, balance=0):
        self.name = name
        self.account_number = account_number
        self.balance = balance
        self.transactions = []

    def deposit(self, amount):
        if amount > 0:
            self.balance += amount
            self.transactions.append(f"Deposited: Rs.{amount}")
            print("Deposit Successful!")
        else:
            print("Invalid Amount!")

    def withdraw(self, amount):
        if 0 < amount <= self.balance:
            self.balance -= amount
            self.transactions.append(f"Withdrawn: Rs.{amount}")
            print("Withdrawal Successful!")
        else:
            print("Insufficient Balance or Invalid Amount!")

    def check_balance(self):
        print("Account Holder:", self.name)
        print("Account Number:", self.account_number)
        print("Current Balance: Rs.", self.balance)

    def transaction_history(self):
        print("\nTransaction History:")
        for transaction in self.transactions:
            print(transaction)


account = BankAccount("Srushti", 123456, 5000)
account.check_balance()
account.deposit(2000)
account.withdraw(1000)
account.check_balance()
account.transaction_history()
