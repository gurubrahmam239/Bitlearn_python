
"""
9. Polymorphism in the Real World: Area of Shapes
Scenario:
You’re making a geometry tool. Different shapes need to compute area, but each does it differently.

What you’ll learn:
Polymorphism: different classes, same interface
Practical OOP design patterns

Task:
Log Session a Shape base class with an area() method, then implement it differently in Circle and Square.

Example:
If you create a Square with side 4 and call area():

Expected Output:
16
"""

#Base class
class Shape:
    def area(self):
        pass

#Derived class
class Square(Shape):
    def __init__(self, side):
        self.side = side

    def area(self):
        return self.side * self.side

#Create object
square = Square(4)

#Print area
print(square.area())
