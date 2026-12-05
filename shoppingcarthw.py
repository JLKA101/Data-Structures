#create shopping cart class w customer name, cart items, discount %
#init cart using constructor
#get and set for applicable properties e.g. discount
#write methods to add and remove products, change quantities and display cart
#calculate subtotal, discount, final bill
#prevent invalid quantities and discounts outside allowed range
class Cart:
    def __init__ (self, customer, discount = 0): #discount and customer parameter deleted
        self.customer = customer
        self.items = []
        self.discount = discount
        
       

    def get_discount(self):
        return self.discount
    def set_discount(self, discount):
        if discount >= 0 and discount <= 50:
            self.discount = discount
        else:
            print("discount must be between 0 and 50%.")
    def add_item(self, item):
        self.items.append(item)
        print(item, "added to the cart. ")
    def remove_item(self, item):
        if item in self.items:
            self.items.remove(item)
            print(item, "removed from cart. ")
        else:
            print("Item not found. ")
    def display(self):
        print("\nCustomer: ", self.customer)
        print("Cart Items: ")
        if len(self.items)==0:
            print("Your cart is empty. ")

        else:
            for item in self.items:
                print("-", item)
    def calculate_subtotal(self):
        return len(self.items)*100
    def calculate_discount(self):
        subtotal = self.calculate_subtotal()
        return subtotal * self.discount / 100
    def final_bill(self):
        subtotal = self.calculate_subtotal()
        discount_amount = self.calculate_discount()

        print("\n----- BILL -----")
        print("Subtotal: Rs.", subtotal)
        print("Discount:", self.discount, "%")
        print("Discount Amount: Rs.", discount_amount)
        print("Final Bill: Rs.", subtotal - discount_amount)

customer = input("Enter customer name: ")
my_cart = Cart(customer)
while True:
    print("\n1. Add Item\n2.Remove Item\n3.Display Cart\n4. Change Discount\n5. View Bill\n6. Exit")
    choice = input("Enter your choice: ")

    if choice == "1":
        item = input("Enter item name: ")
        my_cart.add_item(item)

    elif choice == "2":
        item = input("Enter item name: ")
        my_cart.remove_item(item)

    elif choice == "3":
        my_cart.display()

    elif choice == "4":
        discount = float(input("Enter discount percentage: "))
        my_cart.set_discount(discount)

    elif choice == "5":
        my_cart.final_bill()

    elif choice == "6":
        print("Thanks for shooping")
        break

    else:
        print("Invalid choice!")