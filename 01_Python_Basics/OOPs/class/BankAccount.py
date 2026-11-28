class BankAccount:
    def __init__(self, name, balance):
        self.name = name    #public
        self.__balance = balance  #private - data mangling

    def get_balance(self):
        return self.__balance

    def set_balance(self, newBalance):
        self.__balance = newBalance

acc1 = BankAccount("Navin", 100_000)
acc2 = BankAccount("Bharat", 200_000)

acc1.set_balance(acc2.get_balance())
print(acc1.name, acc1.get_balance())
print(acc1.name, acc1._BankAccount__balance) # This is the example which violates Data-Hiding
