#  getter use:
   # class car:
#     def __init__(self,make,model):
#         self.make=make
#         self.model=model  
        
        
# # obj=car(200,2006)
# # obj.make=600
# # print(obj.make)  
#      #   abb private attribute ka use karenge:
# class car:
#     def __init__(self,make,model):
#         self.__make=make
#         self.__model=model  
        
#     def get_make(self):  # this method is getter method 
#         return self.__make 
#     # ye setter hai  
#     def set_make(self,make):
#        self.__make=make
#        return self.__make 
# obj=car(200,2006)
# # obj.__make=600  # kia paata chala ke ham kisi private attribute ko ya 
#                 # private method ko directly na tou access kar sakhte hain naa hi uss ki 
#                 # value print karwa sakhte hain
# # print(obj.make) 
# #  agar mughe access karna hai private attribute ya method ko tou getter or setter ka use kar sakhte hain  
# var1=obj.get_make() 
# print(var1)
# var2=obj.set_make(800)
# print(var2)        
# "9. Create a class 'MobilePhone' with private attribute battery percentage. Use getter and setter\n",
#   "methods to update battery with validation (0â€“100 only)."
class MobilePhone:
   def __init__(self,bp):
      self.__battery_percentage=bp
   def get_update(self):
         return self.__battery_percentage
   def set_update(self,batterypercentage):
         if(batterypercentage>0 and batterypercentage<=100):
            self.__battery_percentage=batterypercentage   
            return self.__battery_percentage
         
         
      
mp=MobilePhone(56)
v1=mp.get_update() 
print("THIS IS YOUR BATTERY PERCENTAGE",v1,"%")
v2=mp.set_update(45)
print("This is your updated battery percentage:",v2,"%")
       