# Parent class
class Shape:
    
    def area(self):
        pass
    
    def perimeter(self):
        pass


# Child class - Rectangle
class Rectangle(Shape):
    
    def __init__(self, length, width):
        self.length = length
        self.width = width
    
    def area(self):
        return self.length * self.width
    
    def perimeter(self):
        return 2 * (self.length + self.width)


# Child class - Square
class Square(Rectangle):
    
    def __init__(self, side):
        super().__init__(side, side)


# Creating objects
rect = Rectangle(10, 5)
sq = Square(4)

# Displaying results
print("Rectangle Area:", rect.area())
print("Rectangle Perimeter:", rect.perimeter())

print("Square Area:", sq.area())
print("Square Perimeter:", sq.perimeter())
