# Write a program that:
# 1. Initially sets order_placed = False.
# 2. Asks the customer whether payment was successful (yes/no).
# 3. If payment was successful, changes order_placed to True.
# 4. Checks the flag and displays:
#   - "Order confirmed!"
#   - "Order not confirmed!"

order_placed = False

customer_input = input("Was the transaction successful Yes/ No: ").lower()

if customer_input == "yes":
    order_placed = True

if order_placed:
    print("Order Confirmed!")
else:
    print("Order not Confirmed")
