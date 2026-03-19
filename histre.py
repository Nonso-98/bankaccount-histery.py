class BankAccunot :

    def __init__(self):
        self.amount = 0
        self.transaction_history = [] 


    def deposit(self, amount):
        self.amount +=  amount
        print(f" succefull deposited :{amount}" )


    def withdrawal (self, amount):
        if amount > self.amount:
            print("insufficient founds ")
        else:
            self.amount -= amount
            print("withdrawal was succefuly") 

    def add_transaction_history (self, name, tx_type, bank, amount, date): 
      
        self.transaction_history.append({
           "name": name,
            "type": tx_type,
            "bank": bank,
            "amount": amount,
            "date": date,    })    


    def show_account_balance(self):
        print(f"main balance:{self.amount}")
        


    def show_deposit_history(self):
        print("\nDeposit history:")
        for t in self.transaction_history:
            if t["type"] == "deposit":
                print(t)

    # def show_deposit_history(self):
    #     print("\ntransaction history:")
    #     for t in  self.transaction_history:
    #         if t["type"]== "deposit":
    #          print(t)

    def show_withdrawal_history(self):
        print("\nWithdrawal history:")
        for t in self.transaction_history:
            if t["type"] == "withdrawal":
                print(t)


    # def show_withdrawal(self):
    #     print("\ntransaction history:")
    #     for t in self.transaction_history:
    #         if t["type"]== "withdrawal":
    #          print(t)


    def show_transaction_history(self):
        print("\ntransaction history:")
        for t in self.transaction_history:
             print(t)
    # def show_acconut_history(self, daily_history):
    #     print(f"the is acconut: {daily_history} ")
    #     history = 0
    #     where history = daily_history
    #     if history ['history'] == daily_history:
    #         print("the history is correct")


    def show_daily_history(self, date):
        print(f"\n daily history for {date}:")
        for t in self.transaction_history:
            if t ["date"] == date:
                print (t)




bank = BankAccunot()


bank.deposit( 50000)
bank.add_transaction_history("hope", "deposit", "opay", 5000,"6/7/2024")


# bank.withdrawal(8000)
# bank.add_transaction_history(" uche", "zinthbank", 8000, "6/5/2025" )

bank.withdrawal(8000)
bank.add_transaction_history("uche", "withdrawal", "zenithbank", 12000, "6/5/2025")



bank.show_account_balance()
#bank. show_deposit_history()
#bank.show_withdrawal_history()
bank. show_transaction_history()
bank. show_daily_history ("6/5/2025")


