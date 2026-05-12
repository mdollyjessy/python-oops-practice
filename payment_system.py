class CreditCardPayment:
    def __init__(self, amount):
        self.amount = amount
    
    def pay_amount(self):
        print(f"{self.amount} is paid through credit card")
    
class UPIPayment(CreditCardPayment):
    def __init__(self, amount):
      self.amount = amount

    def pay_amount(self):
        print(f"{self.amount} is paid through UPI Payment App")
    
class Cash(CreditCardPayment):     
    def __init__(self, amount):
        self.amount = amount
       
    def pay_amount(self):
        print(f"{self.amount} is paid through Cash")

P1 = UPIPayment(30000)
P1.pay_amount()
