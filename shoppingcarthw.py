#create shopping cart class w customer name, cart items, discount %
#init cart using constructor
#get and set for applicable properties e.g. discount
#write methods to add and remove products, change quantities and display cart
#calculate subtotal, discount, final bill
#prevent invalid quantities and discounts outside allowed range
class Cart:
    def __init__ (self, items): #discount and customer parameter deleted
        #self.customer = customer
        self.items = []
        #self.discount = discount
        #discount = None
       

    #def get_discount(self):
        #return self.get_discount()
    #def set_discount(self, discount):
        #if discount > 0:
            #self.discount = discount
        #else:
            #print("No discount applied.")
    def add_item(self):
        self.items.append(item)
    def remove_item(self):
        self.items.remove(itemi)
    def display(self):
        return self.items

my_cart = Cart(items=)
while True:
    query = input("Would you like to add an item, remove an item, or display items in your cart? ")
    if query == "Add":
        item = input("What item would you like to add to your cart? ")
        my_cart.add_item(item)
    elif query == "Remove":
        itemi = input("What item would you like to remove from your cart? ")
        my_cart.remove_item(itemi)
    elif query == "Display":
        print("The contents of your cart: ")
        my_cart.display()
    else:
        print("Invalid query. Type 'Add', 'Remove' or 'Display'.")