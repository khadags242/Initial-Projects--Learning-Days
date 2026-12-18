# Write a Python program that:
# 1. Processes a maximum of 8 orders.
# 2. For each order, asks the user to enter the order amount.
# 3. If the amount is -1, immediately stop processing further orders using break.
# 4. If the amount is 0, skip that order using continue (no processing needed).
# 5. If the order amount is below ₹1,000, display "Small order".
# 6. If the order amount is ₹1,000 or more, display "Priority order" and increment a priority-order counter.
# 7. At the end, display:
#    - Total priority orders.
#   - Total small orders.
#   - Total zero-value orders skipped.

zero_order = 0
small_order = 0
priority_order = 0

for order in range(1, 9):
    user_input = int(input(f"Please enter the order amount number{order}: "))

    if user_input == -1:
        break
    elif user_input == 0:
        print(f"Order number{order} is Zero Order")
        zero_order += 1
        continue
    elif user_input < 1000:
        print(f"Order number{order} is Small Order")
        small_order += 1
    else:
        print(f"Order number{order} is Priority Order ")
        priority_order += 1

print(f"Total priority Order:   {priority_order}")
print(f"Total small order:  {small_order}")
print(f"Total Zero Order:   {zero_order}")
