class Shape:
    def _init_(self, name):
        self.name = name

    def show(self):
        print("Shape:", self.name)


class Circle(Shape):
    def _init_(self, radius):
        super()._init_("Circle")
        self.radius = radius

    def show(self): 
        pi = 3.14
        area = pi * self.radius * self.radius
        print("Shape:", self.name)
        print("Dimensions: Radius =", self.radius)
        print("Area:", area)



c = Circle(5)
c.show()