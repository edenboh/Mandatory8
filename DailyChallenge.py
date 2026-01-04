class Circle:
    def __init__(self, radius):
        self.radius = radius

    def __str__(self):
        return f"Circle with radius {self.radius}"

    def __add__(self,anotherCircle):
        newRadius=self.radius+anotherCircle.radius
        newCircle=Circle(newRadius)
        return newCircle
    def __gt__(self,anotherCircle):
        if(self.radius>anotherCircle.radius):
            return True
        else:
            return False
    def __eq__(self,anotherCircle):
        if(self.radius==anotherCircle.radius):
            return True
        else:
            return False
        if(self.radius<anotherCircle.radius):
            return True
        else:
            return False


circle1 = Circle(12)
circle2 = Circle(13)
circle3 = Circle(12)
circle4 = Circle(28)

circle5 = circle2 + circle3

print(circle1)           
print(circle5)            

print(circle3 > circle4)  
print(circle1 == circle3)
circles = [circle1, circle2, circle3, circle4, circle5]
circles_sorted = sorted(circles)

print(circles_sorted)