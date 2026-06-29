class Bankaccount:
    def  __init__(self,acc_num,holder_num,bal):
        self.acc_num = acc_num
        self.holder_num = holder_num
        self.bal = bal

    def display(self):
        print(self.acc_num,self.holder_num,self.bal)
class Savingaccount(Bankaccount):
    def __init__(self, acc_num, holder_num, bal,interest_rate,bal_after_interest):
        super().__init__(acc_num, holder_num, bal)
        self.interest_rate = interest_rate
        self.bal_after_interest=bal_after_interest


    def diplay_saving(self):
        print(f"Interest rate:{self.interest_rate},balance after interest rate :{self.bal_after_interest}")
account_instance = Savingaccount("accno2345","bhno456",345667,0.07,56789)
account_instance.display()
account_instance.diplay_saving()