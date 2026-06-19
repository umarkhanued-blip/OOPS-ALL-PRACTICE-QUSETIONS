#    "2. Design a class 'Student' with attributes name and marks. Create a method to calculate grade\n",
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
              