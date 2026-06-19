#  "5. Create a class 'Employee' with basic salary. Add a method to calculate total salary including\n",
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