# Creating the class
class Expression:
    
    # Constructor to initialize instance attributes
    def __init__(self, num1, num2, num3):
        self.num1 = num1
        self.num2 = num2
        self.num3 = num3
    
    # Method to calculate and print addition
    def add(self):
        result = self.num1 + self.num2 + self.num3
        print("The sum of the three numbers is:", result)

# Creating objects of the class
obj1 = Expression(10, 20, 30)
obj2 = Expression(5, 15, 25)

# Calling the method using objects
obj1.add()
obj2.add()
