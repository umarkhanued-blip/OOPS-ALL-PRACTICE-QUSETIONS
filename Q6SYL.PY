#   "6. Design an abstract class 'Shape' with a method 'area()'. 
# Create subclasses 'Circle' and\n",
#    "'Rectangle' and implement area calculation logic."
from abc import ABC,abstractmethod
class shape(ABC):
    @abstractmethod
    def area():
       pass 
        
class circle(shape):
    def __init__(self,radius):
        self.radius=radius
    def area(self):
        
      Area=3.14*(self.radius*self.radius)
    
      return Area    
        
class rectangle(shape): 
    def __init__(self,lenght,width):
        self.width=width
        self.lenght=lenght
    def area(self):   
     Area=self.lenght*self.width
     return Area
     # iss question ko stataic method ke zarye karo
    
    
    

a1=circle(7)
print("this is your circle radius",a1.area())
a2=rectangle(3,8)
print("this is area of rectangle",a2.area())