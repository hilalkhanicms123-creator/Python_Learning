# Create Account class with 2 attributes balance and account no-
# Create Methods for Debit, credit & printing the balance.


class Account:
    def __init__(self, Balance, Account_No):
        self.balance = Balance
        self.acc_no = Account_No

    def Debit(self, Debit):
        if Debit > self.balance:
            print("Insufficient Balance!")
        else:
            self.balance -= Debit
            print("Rs.", Debit, "debited successfully.")

    def Credit(self, Credit):
        self.balance += Credit
        print("Rs.", Credit, "credited successfully.")

    def Get_Balance(self):
        print("Account Number:", self.acc_no)
        print("Current Balance: Rs.", self.balance)


Acc1 = Account(1905, "0348-1915581")

Acc1.Get_Balance()

Acc1.Debit(500)
Acc1.Credit(1000)

Acc1.Get_Balance()
