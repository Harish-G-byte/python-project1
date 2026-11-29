class bankaccount:
    def __init__(self,init_balance):
        self.balance=init_balance
    def getbalance(self):
        return self.balance
    def deposit(self,amount):
        if amount>0:
            self.balance+=amount
            print(f"Deposite: {amount}\nBalance Amount:{self.balance}")
        else:
            print('Deposite amout must be positive')
    def withdraw(self,amount):
        if 0<amount<=self.balance:
            self.balance-=amount
            print(f'withdraw:{amount}\nBalace Amount:{self.balance}')
        else:
            print("Insufficient balance or invalid amount")
objAcc=bankaccount(1000)

print("""
1. Balance Enquire press 1
2. Deposit press 2
3. withdraw press3""")

choice=int(input("Enter you choice:"))
if choice==1:
    print("Balance:",obj.getbalance())
elif choice==2:
    amount=int(input("Enter your deposite amount"))
    obj.deposit(amount)
elif choice==3:
    amount=int(input("Enter your withdrawal amount"))
    obj.withdraw(amount)
else:
    print("Invalid choice")
