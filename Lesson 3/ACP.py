# Creating a class named Robot
class Robot:
    
    # Constructor to initialize name
    def __init__(self, name):
        self.name = name
    
    # Method to introduce the robot
    def introduce(self):
        print("Hello! My name is", self.name)

# Creating objects of the Robot class
robot1 = Robot("Tom")
robot2 = Robot("Jerry")

# Calling the introduce method
robot1.introduce()
robot2.introduce()
