class Product:

    count = 0

    def __init__(self, name, price):
        self.name = name
        self.price = price
        Product.count += 1

    def get_info(self):
        print(f"{self.name} has a price of Rs.{self.price}")

    @classmethod
    def get_count(cls):
        print(f"Total count of products: {cls.count}")

    @staticmethod
    def calc_discount(price, discount):
        print(f"Discounted price of products: {price - (price * discount / 100)}")


p1 = Product("iphone", 130000)
p2 = Product("Laptop", 240000)
p3 = Product("Pen", 200)

p1.get_info()
p2.get_info()
p3.get_info()

Product.get_count()
p1.calc_discount(p1.price, 15)