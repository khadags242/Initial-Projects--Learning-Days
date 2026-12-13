# A grocery delivery company charges customers based on their order value:
# Order value	Delivery charge
# Below ₹500	₹50
# ₹500 to below ₹1,000	₹25
# ₹1,000 or above	Free
# Write a Python program that:
# 1. Takes the order value as input.
# 2. Checks that the value is positive.
# 3. Calculates the delivery charge.
# 4. Displays:
#   - Grocery order value
#   - Delivery charge
#   - Final amount payable
# 5. Displays an error message for zero or negative values.

order_value = float(input("Please enter the order value: "))


while order_value <= 0:
    print("Invalid Order Value!! Please try again")
    order_value = float(input("Please enter the order value: "))

if order_value < 500:
    delivery_charge = 50
elif order_value < 1000:
    delivery_charge = 25
else:
    delivery_charge = 0

print(f"- Grocery order value: {order_value}")
print(f"- Delivery charge: {delivery_charge}")
print(f"- Final amount payable: {order_value + delivery_charge}")
