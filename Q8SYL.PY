# "8. Build a class 'ShoppingCart' where user can add items with price. Implement logic to calculate\n",
#    "total bill and apply discount if total exceeds a certain amount." 
class shopping_cart:
    def __init__(self,items,prices):
        self.items=items
        self.prices=prices
        
    def bill_calculation(self):
        
        
        balance=balance+self.prices
        item_count=item_count+1 
        if(balance>=5000):
            discount=5/100
            discount=balance*discount
            balance=balance-discount
            return balance
        return balance
       
    
obj1=shopping_cart("ice cream",2000)
obj2=shopping_cart("fast food",5000)
obj3=shopping_cart("rent",1500)
bill1=obj1.bill_calculation()
bill2=obj2.bill_calculation()
bill3=obj3.bill_calculation()
print("This is your total_ balance:",bill1+bill2+bill3)
print("with 5 percent discount")
# obj4=obj1.total_items()

#  kouch logical errors hain jo solve karn abqi hain:
