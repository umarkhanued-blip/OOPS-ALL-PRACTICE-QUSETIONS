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