"1. Create a class 'BankAccount' with attributes account holder name, account number, and\n",
    "balance. Add methods for deposit and withdrawal. Implement logic to prevent withdrawal if balance
    \n",
    "is insufficient."
class BankAccount:
    def __init__(self,accholder,accnumber,accbalance):
        self.accholder=accholder
        self.accnumber=accnumber
        self.accbalance=accbalance 
       
    def deposits(self):
        self.lastbalance=self.accbalance
        print("your last balance:",self.lastbalance)
        deposite=int(input("Enter your deposite amount:"))
        self.newbalance=self.accbalance+deposite
        print("your new balance:",self.newbalance)
     
# jab aaap bank jaate hain tou direct withdrwal karte hain deposits function jab call nahi hoga tou error aajaye ga :
 # kunke withdrwal function depent karaha hai deposite function ke upar:
    def withdrawal(self):
         withdrawl=int(input("Enter your withdrwal amount:"))
         if(withdrawl<=self.newbalance):
             self.newbalance=self.newbalance-withdrawl
             print("you have sufficient balance:",self.newbalance)
            

        
# Implement logic to prevent withdrawal if balance
    # \n",
    # "is insufficient."
c1=BankAccount("MeezanBank",5678,56000)    
c1.deposits()
c1.withdrawal()
c1.withdrawal()
c1.withdrawal()
#   KOUCH LOGIC MISTAKE HI USS KO RESOLVE KARENGE:
    "2. Design a class 'Student' with attributes name and marks. Create a method to calculate grade\n",
#     "based on marks using conditions (A, B, C, Fail)." 
class student:
      print("This is result DAY:")
      def __init__(self,name,marks):
          self.name=name
          self.marks=marks
          
      def grade_calculation(self,marks):
          self.marks=marks
          if(self.marks>=90):
              print(f"""{self.name}:you got 'A' grade""")
          elif(self.marks>=80):
              print(f"""{self.name}:you got 'B' grade""")
          elif(self.marks>=70):
              print(f"""{self.name}:you got 'C' grade""")
          else:
              print(f"""{self.name}:you are fail""")    
c1=student("umar",98)
c1.grade_calculation(30)
# iss code ke nadr ye howa ke pehle ham ne object ko value pass ki tou wo ("umar",98)attribute main save howi abb jab ham ne grade_calculation
# function ko call keya tou marks parameter  bhi pass keya jis ki value 30 thea lekin phir ham ne code main self.marks 
# ko use keya jis se ye howa ke ham ne marks parametere ka use hi nahi keya jis se naswer ay you got a grade
# phir ham ne self.marks=mrks ki value change karwa de abb uss ne 30 se check kia abb umar fail thea:
        #   "3. Create a class 'ElectricityBill' for a KE-electric consumer
# . Include units consumed and calculate\n",
# "bill based on slab rates (e.g., different price per unit for different ranges)."
# K-Electric (KE) Tariff BreakdownAgar aap Non-Protected Category (aam domestic sarfeen) main aate hain
# , toh base unit rates (bairon taxes aur surcharges) 
# kuch is tarah hain:01 - 100 units: Rs. 13.45
# per unit101 - 200 units: Rs. 17.56
# per unit201 - 300 units: Rs. 33.10 
# per unit301 - 400 units: Rs. 37.99 
# per unit401 - 500 units: Rs. 40.22
# per unit:500+ units: Rs. 42.50 

    
class ElectricBill:
    print("___THIS IS KE BILL FOR K-ELECTRIC CONSUMERS___")
    def __init__(self,unit_consumer,unit_consumed):
        (self.ucr)=unit_consumer
        self.ucd=int(unit_consumed)
        
        
    def slap_rates(self):
        tax=0
        charges=0
        
        if(self.ucd<=100):
           tax=13.45
           charges=self.ucd*tax
        elif(self.ucd<=200):
            tax=17.56
            charges=(self.ucd-100)*tax+ (self.ucd-100)*13.45
        elif(self.ucd<=300):
            tax=33.10
            charges=(self.ucd-200)*tax+ (self.ucd-200)*13.45 + (self.ucd-200)*17.56
        return charges   
unit=int(input("Bhi kitne unit consume keye hain aap ne:"))     
E1=ElectricBill("umar",unit)
E2=E1.slap_rates()
print(f"""f THIS IS YOUR ELECTRIC BILL:{E2}""")        
              
   . Design a class 'Vehicle' and create subclasses 'Car' and 'Bike'. Override a method\n",
#    "'start_engine()' differently in each subclass to demonstrate polymorphism."
#  Vehicle (Main Parent Class)Ek base class banayein jiska naam 
# Vehicle ho.Iss class ke andar ek method (function) banayein 
# jiska naam start_engine() ho.Iss method main bas
# ek simple sa message print karwa dein (jaise: "Vehicle engine starting...").2.
# Car (Child Class)Ek nayi class banayein Car naam ki
# jo Vehicle class se inherit kare (yaani uski child class ho)
# .Iss class ke andar bhi bilkul same naam ka method start_engine() banayein.
# Isay Method Overriding kehte hain
# .Iss overridden method main car ke hisab se message print karein 
# (jaise: "Car engine starts with a key turn: Vroom vroom!").3. 
# Bike (Child Class)Ek aur class banayein Bike naam ki jo Vehicle class se inherit kare
# .Iss main bhi same naam ka method start_engine() banayein.
# Iss main bike ke hisab se message print karein (jaise: "Bike engine starts with a kick: Rump rump!")
# .Iska Faida (Polymorphism)Jab aap Car aur Bike ke alag alag objects banayenge aur dono par same function
# start_engine() call karenge, to dono apne apne tareeqe se alag output dein ge.
# Issi cheez ko polymorphism kehte hain (naam ek, kaam alag).
class vehicle:
    def method(self):
        print("Car Started:")
        
class car(vehicle):
    def method(self):
        print("car started: with virom virom")    
class bike(vehicle):
    def method(self):
        print("bike started : DHOOM DHOOM")
obj=vehicle() 
obj1=car() 
 
obj2=bike()  
obj.method()  
obj1.method()  
obj2.method()  
# isi cheez ko polimorphism overriting kehte hain ek hi namm ka method alg alg class main but different meaning:             
        
  . Create a class 'Employee' with basic salary. Add a method to calculate total salary including\n",
#    "bonus (10%) and tax deduction (5%)."
class employee:
    print("calculate employee salary:")
    def __init__(self,id,salary):
        self.id=id
        self.salary=salary
    def TOTAL_SALARY(self):
        tax=self.salary*(5/100)
        bonus=self.salary*(10/100)
        self.salary=self.salary+bonus-tax
        return self.salary   
    
    
    
    
obj1=employee("fa25",30000)
obj2=obj1.TOTAL_SALARY()
print("This is your total salary",obj2)        
  "6. Design an abstract class 'Shape' with a method 'area()'. 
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
# "7. Create a class 'HospitalPatient' with attributes name, age, and disease. Add a method to\n",
    # "determine priority (Emergency if age > 60 or serious disease)."
class HospitalPatient:
    def __init__(self,name,age,disease):
        self.name=name
        self.disease=disease 
        self.age=age 
    def priority(self):
           if(self.age>=60):
           
               if(self.disease.lower()=="serious"):
                   a="EMERGENCY CASE"
                   return a
               else:
                   b="NORMAL CASE"
                   return b
               
s1=HospitalPatient("Hassan",60,"serous")
s2=s1.priority()  
print("CONDITION:",s2)  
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
          