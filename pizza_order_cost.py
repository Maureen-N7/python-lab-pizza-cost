
# Pizza Order Cost Calculator

# 1. Get order details from the user
pizza_size = input("Enter pizza size (small or large): ").lower()
toppings = int(input("Enter number of toppings: "))
distance = float(input("Enter delivery distance in miles: "))

# 2. Calculate the base price
if pizza_size == "small":
    base_price = 8
elif pizza_size == "large":
    base_price = 12
else:
    print("Invalid pizza size.")
    base_price = 0

# 3. Calculate the cost of toppings
topping_cost = toppings * 1

# 4. Calculate the delivery fee
if distance == 0:
    delivery_fee = 0
elif distance <= 5:
    delivery_fee = 2
else:
    delivery_fee = 2 + (distance - 5) * 1

# 5. Calculate the total cost
total_cost = base_price + topping_cost + delivery_fee

# 6. Display the total cost
print(f"Your total order cost is: ${total_cost:.2f}")
