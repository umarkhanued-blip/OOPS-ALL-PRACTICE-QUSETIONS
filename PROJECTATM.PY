"Smart Routing" OR "Contextual Menu":
# CREATE A REAL LIFE ATM MACHINE PROGRAM:       
class atm_machine:
    print("This is an ATM Machine:")
    def __init__(self,accholder,accbalance,accnumber):
        self.accholder=accholder
        self.accbalance=accbalance
        self.accnumber=accnumber
    def checker(self):
        if self.accholder=="Meezan" and self.accnumber=="6768":
            print(f"""This is your acc balance{self.accbalance}""")
            if(self.accbalance>0):
                print("DEPOSITE KARNA CHAHTE HO YA PHIR WITHDRWAL")
                deposite=int(input("KITNA AMOUNT DEPOSITE KAROOGE :"))     
                withdrawl=int(input("KITNA AMOUNT DEPOSITE KAROOGE :"))
                def withdrwal (self):
                    print("tumhara pechala balance",self.accbalance)
                    self.accbalance=self.accbalance-withdrawl
                    print("tumhar abb balance",self.accbalance)
                def deposits (self):
                    print("tumhara balance:",self.accbalance)
                    self.accbalance=deposite+self.accbalance
                        
            elif(self.accbalance<=0):
                print("bhi sirf depoite kar sakhte ho withdrwal karne ke lye balance nahi tumhare pass")         
                deposite=int(input("KITNA AMOUNT DEPOSITE KAROOGE :"))
                     
              