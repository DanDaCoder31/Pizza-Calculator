print("Welcome to Pizza Planet!")
print("We offer delicious pizzas with customizable toppings and delivery options.")
print("Let's get started with calculating your order.")

small_price = 8.00
large_price = 12.00
topping_price = 1.00

BASE_DELIVERY_FEE = 2.00
BASE_MILES = 5.0
EXTRA_MILE_FEE = 1.00

size = input("What size pizza do you want? small / large").strip().lower()
toppings = int(input("How many toppings do you want? Each topping is 1.00 extra"))
miles = float(input("how many miles for delivery?"))

#determine pizza cost 
if size == "small":
    pizza_cost = small_price
elif size == "large":
    pizza_cost = large_price
else:
    print("Invalid size selected. Please enter small or large.")

 
topping_cost = toppings * 1.00

if miles <= BASE_MILES:
    delivery_fee = BASE_DELIVERY_FEE
else:
    delivery_fee = BASE_DELIVERY_FEE + ((miles - BASE_MILES) * EXTRA_MILE_FEE)

total_cost = pizza_cost + topping_cost + delivery_fee 

print("\n--- Order Summary ---")
print(f"Pizza size: {size} - ${pizza_cost:.2f}")
print(f"Toppings ({toppings} @ ${topping_price:.2f} each): - ${topping_cost:.2f}")
print(f"Delivery fee for {miles} miles: - ${delivery_fee:.2f}")
print(f"Total cost: - ${total_cost:.2f}")