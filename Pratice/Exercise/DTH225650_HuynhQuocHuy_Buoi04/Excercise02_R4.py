class BankAccount:
    def __init__(self,accountNumber,name,balance):
        self.accountNumber = accountNumber
        self.name = name
        self.balance = balance
        
    def Deposit(self):
        d = int(input("Enter amount to deposit: "))
        self.balance = self.balance+d

    def Widthdrawal(self):
        w = int(input("Enter amount to withdraw: "))
        while(w > self.balance):
            print("Insufficient account balance for withdrawal")
            w = int(input("Enter amount to withdraw: "))
        else:
            self.balance=self.balance-w

    def bankFees(self):
        self.balance=self.balance-self.balance*0.05

    def Display(self):
        print("Account Number: ",self.accountNumber,"\nAccount Name: ",self.name,"\nAccount Balance: ",self.balance,"\n")
    
#Testing the code:
newAccount = BankAccount(2178514584,"Albert",2700)
#create Withdravel Test
newAccount.Widthdrawal()
#create deposit test
newAccount.Deposit()
#Display account informations
newAccount.Display()    




    