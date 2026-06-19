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

