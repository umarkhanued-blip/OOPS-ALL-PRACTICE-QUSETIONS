# "10. Design a class 'Library' where users can borrow and return books. Add logic to check\n",
    # "availability before issuing a book."
class library:
    def __init__(self,book_name,user_name,user_identity):
        self.book_name=book_name
        self.user_name=user_name
        self.user_identity=user_identity
        self.quantity=1
    def borrow(self):
          book_availabe="andreometa"
       
          if(self.quantity>=1):
              
           if(self.book_name=="andreometa"): 
               print("BOOK ARE AVILABLE")
               self.quantity-=1
          else:
              print("book are not avilable")    
    def return1 (self,book_name):
        
        if(self.book_name=="andreometa"):
           self.quantity+=1 
           print("book return ho gye hai ")
                        
        
    
    
    
    
    
    
    
    
liab=library("andreometa","umar",56)
liab.borrow()    
liab.borrow()
liab.return1("andreometa")
liab.borrow()    
    
liab.borrow()    
    
    
    
    
    
    
    
