#Encapuslation
class computer():
    def __init__(self):
        self.__maxPrice = 900
    def sell(self):
        print("selling price is", self.__maxPrice)
    def editMaxprice(self, price):
        self.__maxPrice = price
obj = computer()
obj.sell()

obj.__maxPrice = 1000
obj.sell()

obj.editMaxprice(2000)
obj.sell()