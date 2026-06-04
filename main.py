class cat:
    def __init__(self, name, age):
        self.name = name
        self.age = age
    def info(self):
        print(f"{self.name} is {self.age} years old.")
    def make_sound(self):
        print("Meow!")
class dog:
    def __init__(self, name, age):
        self.name = name
        self.age = age
    def info(self):
        print(f"{self.name} is {self.age} years old.")
    def make_sound(self):
        print("Woof!")
cat1 = cat("Whiskers", 3)
dog1 = dog("Buddy", 5)
for i in (cat1, dog1):
    i.info()
    i.make_sound()


class computer:
    def __init__(self):
        self.__maxprice = 1000
    def sell(self):
        print(f"Selling Price: {self.__maxprice}")
    def setmaxprice(self, price):
        self.__maxprice  = price

c = computer()
c.sell()

c.__maxprice = 900
c.sell()

c.setmaxprice(900)
c.sell()