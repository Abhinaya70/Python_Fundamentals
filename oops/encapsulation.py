class BankAccount:
    def __init__(self, account_holder, balance):
        self.account_holder = account_holder
        self.__balance = balance
    def get_balance(self):
        return self.__balance
    def deposit(self, amount):
        if amount > 0:
            self.__balance += amount
            print("Amount deposited successfully")
        else:
            print("Invalid deposit amount")
    def display_balance(self):
        print("Account Holder:", self.account_holder)
        print("Balance:", self.__balance)
account1 = BankAccount("Kiran", 5000)
account1.display_balance()
account1.deposit(2000)
print("Updated Balance:", account1.get_balance())