class bankaccount:
    def __init__(self,initial_balance):
        self.__balance=initial_balance
    def get__balance(self):
        return self.__balance
    def deposit(self,amount):
        """A public method to modify the above balance with validation"""
        if amount>0:
            self.__balance+=amount
            print(f'Deposit:{amount}.new balance:{self.__balance}')
        else:
            print("Invalide deposit amount!")
account=bankaccount(100)
print(f'current balance:{account.get__balance()}')
try:
    print(account.__balance)
except AttributeError as e:
    print(f'\nError:{e}')
account.deposit(50)
