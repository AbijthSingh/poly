class Bank:
    def _init_(self):
        pass
class ATM(Bank):
    def start(self):
        print("bank balance")
class OnlineBanking(Bank):
    def start(self):
        print("Withdraw in bank")

c = ATM()
c.start()

d = OnlineBanking()
d.start()