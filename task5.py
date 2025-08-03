"""
Task 5: Online Shopping Cart
Two friends, Daniella and Godiya, walk into a mall and pick up just one cart to shop with.
Once inside, they split up and go to different wings of the mall, 
but since they share the same cart, everything either of them adds goes into the same cart.

cart = {}
godiya = ???
daniella = ???

During shopping:
- Daniella finds and adds "Shoes" (2 quantity).
- Godiya picks up "Watch" (1 quantity).
- Daniella later changes her mind and removes "Shoes" from the cart.
- Godiya also adds a "Bag" (1 quantity), then later removes it.

At checkout:
- The store takes a snapshot of the final order as an order summary for records.
- The shared cart is then emptied to prepare it for the next customer.
"""
# Shared cart
cart = {}

godiya = cart
daniella = cart

daniella["Shoes"] = 2    
godiya["Watch"] = 1   
daniella.pop("Shoes")      
godiya["Bag"] = 1           
godiya.pop("Bag")           

summary_of_cart = cart.copy()
cart.clear()

print("Godiya's:", godiya)
print("Daniella's:", daniella)
print("Are both views the same cart?", godiya == daniella)
print("Summary of final order:", summary_of_cart)
print("Cart after checkout:", cart)



