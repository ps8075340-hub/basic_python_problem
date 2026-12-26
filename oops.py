# Program to find Area and Perimeter of rectangle.

class Rectangle:
    def __init__(self, length, breadth):
        self.length = length
        self.breadth = breadth

    def display(self):
        area = self.length * self.breadth
        perimeter = 2 * (self.length + self.breadth)

        print("Area:", area)
        print("Perimeter:", perimeter)


length = int(input("Enter length: "))
breadth = int(input("Enter breadth: "))

s1 = Rectangle(length, breadth)
s1.display()