class BankAccount:
    bank_name="sbi"
    def __init__(self,holder,balance):
        self.holder=holder
        self.balance=balance
    def amount(self):
        return self.balance
    @classmethod
    def change_bank_name(cls,new_name):
        cls.bank_name=new_name
    @staticmethod
    def valid_amount(amount):
        if amount <= 0:
            return True
b1=BankAccount("sbi",10000)
print(BankAccount.bank_name)
print(b1.amount())
BankAccount.change_bank_name("union")

print(b1.amount())
print(BankAccount.bank_name)