class product:
    base_tax = 10

    def __init__(self, name, base_price):
        self.name = name
        self.base_price = base_price

    def final_price(self):
        return self.base_price * self.base_tax

    @classmethod
    def change_tax(cls, new_tax):
        cls.base_tax = new_tax

    @staticmethod
    def is_valid(price):
        return price >= 0 and price <= 10000


b1 = product("Bob", 100)
print(b1.final_price())
product.change_tax(10)
print(b1.is_valid(b1.base_price))
print(product.is_valid(-500))
