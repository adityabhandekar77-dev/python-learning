class Wallet:
    def __init__(self):
        self.__balance = 0

    def add_money(self, amount):
        if amount > 0:
            self.__balance +=amount

    def get_balance(self):
        return self.__balance

w = Wallet()
w.add_money(50000)
w.add_money(-444)
print(w.get_balance())

