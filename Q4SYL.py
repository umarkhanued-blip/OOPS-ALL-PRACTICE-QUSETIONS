# "4. Design a class 'Vehicle' and create subclasses 'Car' and 'Bike'. Override a method\n",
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