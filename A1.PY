class Spuare:
    def __init__(self, side):
        self.side = side 

    def area(self):
        print("my area is ", self.side**2)


class Circle:
    def __init__(self, radius):
        self.radius = radius
    

    def __init__(self, radius):
        self.radius = radius


    def area (self):
        print("my area is ", 3.1416*self.radius*self*self.radius)



mySquare = Spuare(5)
myRadius = Circle(5)


for shape in (mySquare, myRadius):
    shape.area()