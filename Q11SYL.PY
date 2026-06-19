# "Write a Python program that creates a class called Bank with properties for\n",
    # "bank names and branches. Include methods to add a branch, remove a branch,\n",
    # "and display all branches. Create an instance of the Bank class and perform\n",
    # "operations to add and remove branches.
class bank:
    def __init__(self,bank_name,bank_branches):
        self.bank_name=bank_name
        self.bank_branches=[]
        self.bank_branches.append(bank_branches)
    def add_branch(self,branch_name):
        self.bank_branches.append(branch_name) 
        print(self.bank_branches)
    def remove_branch(self,branch_name):
        # if(branch_name==self.bank_branches):
        if branch_name in self.bank_branches:
            self.bank_branches.remove(branch_name)
    
    
    
bk=bank("MeezanBank","Gulshan")
bk.add_branch("malir")
bk.add_branch("saudabad")
bk.add_branch("Quidabad")
bk.add_branch("Korangi")
bk.remove_branch("Korangi")
bk.add_branch("Korangi")