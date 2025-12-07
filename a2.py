class computer:
    def __init__(self):
        #private attribue maxprice 
        self.__max_price = 900

    def sell(self):
        print("selling price {}".format(self.__max_price))


    # method to change the private attribute (setter method)
    def setmaxprice(self, price):
        self.__max_prive = price

# create an object 
c = computer()
c.sell()

c.__max_price = 1000
print("attempting to change price directly ")
c.sell()


print("changing the price using the setter function")
c.setmaxprice(1000)
c.sell