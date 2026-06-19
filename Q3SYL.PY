# "3. Create a class 'ElectricityBill' for a KE-electric consumer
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
            unit1=self.ucd-100
            unit2=self.ucd-unit1
            unit1=unit1*tax
            unit2=unit2*13.45
            charges=unit1+unit2
        elif(self.ucd<=300):
            tax=33.10
            unit1=self.ucd-200
            unit2=self.ucd-100-unit1
            unit3=self.ucd-unit1-100
            
            
            unit1=unit1*13.45
            unit2=unit2*17.56
            unit3=unit3*33.10
            charges=unit1+unit2+unit3
           
        return charges   
unit=int(input("Bhi kitne unit consume keye hain aap ne:"))     
E1=ElectricBill("umar",unit)
E2=E1.slap_rates()
print(E2)        
              
                
        
        