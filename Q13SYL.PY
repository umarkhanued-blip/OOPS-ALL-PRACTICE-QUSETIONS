# "Write a Python program that creates a class called 'Shape' with a method to\n",
    # "calculate the area. Create two subclasses, 'Circle' and 'Triangle', that inherit from\n",
    # "the 'Shape' class and override the area calculation method. Create an instance of\n",
    # "the 'Circle' class and calculate its area. Similarly, do the same for the 'Triangle'\n",
    # "class."
from abc import ABC,abstractmethod

# Aapki banayi hui Shape class

class shape(ABC):
    def __init__(self):
        pass    
    
    # Ek khali method banaya kyunki shape ka apna koi formula nahi hota
    @abstractmethod
    def calculate_area(self):
        pass

# 1. Circle Subclass (Shape se inherit kiya)
class Circle(shape):
    def __init__(self, radius):
        super().__init__()
        self.radius = radius # Radius store kiya

    # Parent ke method ko override kiya (apna formula lagaya)
    def calculate_area(self):
        return 3.14 * (self.radius ** 2)

# 2. Triangle Subclass (Shape se inherit kiya)
class Triangle(shape):
    def __init__(self, base, height):
        super().__init__()
        self.base = base     # Base store kiya
        self.height = height # Height store kiya

    # Parent ke method ko override kiya (apna formula lagaya)
    def calculate_area(self):
        return 0.5 * self.base * self.height


# --- Run Karke Check Karte Hain ---

# Circle ka object banaya jiska radius 7 hai
my_circle = Circle(7)
print("Circle ka Area:", my_circle.calculate_area())

# Triangle ka object banaya jiska base 10 aur height 5 hai
my_triangle = Triangle(10, 5)
print("Triangle ka Area:", my_triangle.calculate_area())
