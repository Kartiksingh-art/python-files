class Account:
    def  __init__(self,acc_num,bal):
        self.acc_num=acc_num
        self.bal=bal

class SavingAccount(Account):
    Interest_rate=2.5
    def __init__(self,name,acc_num,bal):
        if self.chk_min_bal(bal):
            super().__init__(acc_num,bal)
            self.name=name
        else:
            print('Minimum bal is rs.500 to open account')

    def deposit(self,amt):
        self.bal=self.bal+amt

    def withdrawal(self,amt):
        if amt<=self.bal:
            self.bal=self.bal-amt
        else:
            print('Insufficient fund :(')

    @classmethod
    def chg_interest_rate(cls,new_rate):
        cls.Interest_rate=new_rate

    @staticmethod
    def chk_min_bal(bal):
        if bal>=500:
            return True
        return False

    def display(self):
        print(f'Name:{self.name}')
        print(f'Account_Number:{self.acc_num}')
        print(f'Balance:{self.bal}')

ct1=SavingAccount('Ayush',102342113,500)
ct1.display()
ct1.deposit(10000)
ct1.display()
ct1.withdrawal(6000)
ct1.display()
ct1.withdrawal(20000)