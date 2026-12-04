Lets Create A Bank Account Using The key concept of Encapsulation :
### Bank Account System
class BankAccount:

    def __init__(self,account_holder,balance):
        self.account_holder= account_holder
        self.__balance = balance
    def get_balance(self):
        print(f"The total Balance is : {self.__balance}")
    def set_deposit(self, amount):
        if(amount >0):
            self.__balance+= amount

            return f"Deposited Amount is : {self.get_balance()}"
        else:
            return "Deposited amount must be greater than the 0"
    def withdraw (self, amount):
        if(self.__balance >= amount):
            self.__balance -= amount
            return f"Withdrawal {amount} is : {self.get_balance()}"
        else:
            return "Insufficient funds in account"
          
