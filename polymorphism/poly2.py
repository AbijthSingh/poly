class book:
    def __init__(self, price):
        self.price = price

    def __add__(self, other):
        return self.price + other.price

b1 = book(200)
b2 = book(150)
print("total price:", b1 + b2)    