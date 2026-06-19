#  "#### 11.Create a Python program using OOP Design an airline reservation system.\n",
    # "\n",
    # "Requirements:\n",
    # "1.Create abstract class Flight\n",
    # "2.Subclasses: Economy, Business, FirstClass\n",
    # "3.Use encapsulation for ticket price\n",
    # "4.Apply discount (children & senior citizens)\n",
    # "5.Add seat availability system\n",
    # "6.Create Passenger booking system\n",
    # "7.Add payment + installment option\n",
    # "8.Apply airport tax (12%)\n",
    # "9.Generate ticket with unique Booking ID\n",
    # "10.Save booking data in file"
# 3: encapsulation for ticket price:
# from abc import ABC, abstractmethod

# # Requirement 1: Abstract class Flight
# class flight(ABC):
#     def __init__(self, passenger_age):
#         self.passenger_age = passenger_age
        
#     @abstractmethod # Tag lagaya taake class legally abstract ban jaye
#     def ticket(self):
#         pass   
    
# # Requirement 2 & 3: Subclass Economy with Encapsulation
# class Economy(flight):
#     def __init__(self, passenger_age):
#         super().__init__(passenger_age)
#         self.__ticket_price = 2000 
#         self.seats=2
        
#     def get_ticketprice(self):
#         return self.__ticket_price
        
#     def set_ticketprice(self, new_price):
#         self.__ticket_price = new_price
#         print(f"THIS IS AN NEW PRICE: {self.__ticket_price}")
        
#     # Requirement 4: Discount System
#     def discount(self):
#         if self.passenger_age <= 10 or self.passenger_age >= 69:
#             discount = self.__ticket_price * (10 / 100)
#             new_rate = self.__ticket_price - discount
#             print(f"""Ticket price for olders and childrens: {new_rate}""")
#         else:
#             print(f"""You pay ticket rate: {self.__ticket_price}""")
#             self.seats-=1
#     def seats_decrease(self):
#         if(self.seats>0):
#             print(f"""SEAT ARE AVIALABLE{self.seats}""")
#             self.seats-=1
#         else:
#             print(f"""seats are not avialble{self.seats}""")
            

#     def ticket(self): # Abstract method implement kiya
#         pass
       
# # Requirement 2 & 3: Subclass Business with Encapsulation
# class Bussiness(flight): 
#     def __init__(self, passenger_age):
#         super().__init__(passenger_age) # Error Fixed: Removed 'self.'
#         self.__ticket_price = 3000 
#         self.seats=20
#     def get_ticketprice(self):
#         return self.__ticket_price
        
#     def set_ticketprice(self, new_price):
#         self.__ticket_price = new_price
#         print(f"THIS IS AN NEW PRICE: {self.__ticket_price}")
 
#     # Requirement 4: Discount System
#     def discount(self):
#         if self.passenger_age <= 10 or self.passenger_age >= 69:
#             discount = self.__ticket_price * (10 / 100)
#             new_rate = self.__ticket_price - discount
#             print(f"Ticket price for olders and childrens: {new_rate}")
#         else:
#             print(f"You pay ticket rate: {self.__ticket_price}")

#     def ticket(self): # Abstract method implement kiya
#         pass
   
#     def seats_decrease(self):
#         if(self.seats>0):
#             print(f"""SEAT ARE AVIALABLE{self.seats}""")
#             self.seats-=1
#         else:
#             print(f"""seats are not avialble{self.seats}""")

# # Requirement 2 & 3: Subclass Firstclass with Encapsulation
# class Firstclass(flight):
#     def __init__(self, passenger_age):
#         super().__init__(passenger_age) # Error Fixed: Added brackets () to super
#         self.__ticket_price = 5000 
#         self.seats=4
    
#     def get_ticketprice(self):
#         return self.__ticket_price
        
#     def set_ticketprice(self, new_price):
#         self.__ticket_price = new_price
#         print(f"THIS IS AN NEW PRICE: {self.__ticket_price}")
        
#     # Requirement 4: Discount System
#     def discount(self):
#         if self.passenger_age <= 10 or self.passenger_age >= 69:
#             discount = self.__ticket_price * (10 / 100)
#             new_rate = self.__ticket_price - discount
#             print(f"Ticket price for olders and childrens: {new_rate}")
#         else:
#             print(f"You pay ticket rate: {self.__ticket_price}")

#     def ticket(self): # Abstract method implement kiya
#         pass
#     def seats_decrease(self):
#         if(self.seats>0):
#             print(f"""SEAT ARE AVIALABLE{self.seats}""")
#             self.seats-=1
#         else:
#             print(f"""seats are not avialble{self.seats}""")
# # --- Testing ---

# # For Economy Class (Passing Age = 8 for Child Discount)
# print("=== ECONOMY ===")
# Ecmy1 = Economy(8) # Error Fixed: Added age argument  
# OLD_PRICE = Ecmy1.get_ticketprice()
# print(f"this is an old price: {OLD_PRICE}")
# Ecmy1.set_ticketprice(1500) 
# Ecmy1.discount()
# Ecmy1.seats_decrease() 
# Ecmy1.seats_decrease() 
# Ecmy1.seats_decrease() 

    
# # For Business Class (Passing Age = 45 for No Discount)
# print("\n=== BUSINESS ===")
# Ecmy2 = Bussiness(45) # Error Fixed: Added age argument  
# OLD_PRICE = Ecmy2.get_ticketprice()
# print(f"this is an old price: {OLD_PRICE}")
# Ecmy2.set_ticketprice(2500)    
# Ecmy2.discount()
# Ecmy1.seats_decrease() 
# Ecmy1.seats_decrease() 
# Ecmy1.seats_decrease() 

# # For First Class (Passing Age = 75 for Senior Citizen Discount)
# print("\n=== FIRST CLASS ===")
# Ecmy3 = Firstclass(75) # Error Fixed: Added age argument  
# OLD_PRICE = Ecmy3.get_ticketprice()
# print(f"this is an old price: {OLD_PRICE}")
# Ecmy3.set_ticketprice(4500)
# Ecmy3.discount() 
# Ecmy3.seats_decrease() 
# Ecmy3.seats_decrease() 
# Ecmy3.seats_decrease() 
# AIRLINE RESERVATION SYSTEM PROGRAM:
class flight:
    def __init__(self,user_name,user_age):
       self.name=user_name
       self.age=user_age
       self.newprice=0
       self.newpriceaftertax=0
       self.discount=0
       self.tax=0
class Economy(flight):
    def __init__(self,user_name,user_age,ticket_number):
       super().__init__(user_name,user_age)
       self.ticketprice=5000
       self.ticketnumber="E1"
    def discount(self):
        if(self.age<=10):
            self.discount=self.ticketprice*(10/100)
            self.newprice=self.ticketprice-self.discount
        elif(self.age>=69):
            self.discount=self.ticketprice*(12/100)
            self.newprice=self.ticketprice-self.discount
        else:
            self.newprice=self.ticketprice
            
    
    def tax(self):
        self.tax=self.newprice*(12/100)
        self.newpriceaftertax=self.newprice-self.tax      
                
    def onetime(self):
        print(f"""THIS IS YOUR NAME:{self.name}\n THIS IS YOUR AGE:{self.age}\n YOUR TICKET NUMBER IS:{self.ticketnumber}\n ANY DISCOUNT:{self.discount}\n Ticket price:{self.newprice} tax:{self.tax} your ticket price after tax:{self.newpriceaftertax}""")  
       
class bussiness(flight):    
    def __init__(self,user_name,user_age,ticketnumber):
        super().__init__(user_name,user_age)
        self.ticketnumber="B1"
    def discount(self):
        if(self.age<=10):
            self.discount=self.ticketprice*(10/100)
            self.newprice=self.ticketprice-self.discount
        elif(self.age>=69):
            self.discount=self.ticketprice*(12/100)
            self.newprice=self.ticketprice-self.discount
        else:
            self.newprice=self.ticketprice
    def tax(self):
        self.tax=self.newprice*(12/100)
        self.newpriceaftertax=self.newprice-self.tax      
    def onetime(self):
        print(f"""THIS IS YOUR NAME:{self.name}\n THIS IS YOUR AGE:{self.age}\n YOUR TICKET NUMBER IS:{self.ticketnumber}\n ANY DISCOUNT:{self.discount}\n Ticket price:{self.newprice} tax:{self.tax} your ticket price after tax:{self.newpriceaftertax}""")  
       
        
        
class firstclass(flight):    
    def __init__(self,user_name,user_age,ticketnumber):
        super().__init__(user_name,user_age)
        self.ticketnumber="F1"
    def discount(self):
        if(self.age<=10):
            self.discount=self.ticketprice*(10/100)
            self.newprice=self.ticketprice-self.discount
        elif(self.age>=69):
            self.discount=self.ticketprice*(12/100)
            self.newprice=self.ticketprice-self.discount
        else:
            self.newprice=self.ticketprice
    def tax(self):
        self.tax=self.newprice*(12/100)
        self.newpriceaftertax=self.newprice-self.tax      
    def onetime(self):
        print(f"""THIS IS YOUR NAME:{self.name}\n THIS IS YOUR AGE:{self.age}\n YOUR TICKET NUMBER IS:{self.ticketnumber}\n ANY DISCOUNT:{self.discount}\n Ticket price:{self.newprice} tax:{self.tax} your ticket price after tax:{self.newpriceaftertax}""")  
       
      
       
       
       
       
ticket=str(input("BHI KONSI FLIGHT LENE HAI"))
print("------Economy------")
print("------Bussiness class------")
print("-----First Class-----")
if(ticket.capitalize=="ECONOMY"):
  EC=Economy("umar",12)
elif(ticket.capitalize=="BUSSINESS CLASS"):
  BC=bussiness("umar",12)
else:
  FS=firstclass("umar",12)
payment=int("PAYMENT ONE TIME DO DE YA TEEN QISTON MAIN")
if(payment=="onetime"):
   if(payment=="onetime" and ticket.capitalize=="ECONOMY"):
      EC.onetime()
   elif(payment=="onetime" and ticket.capitalize=="bussiness"):
      BC.onetime()
   else:
      FS.onetime()

          
    
    
    
  
  
  
  
  
  
  
  
