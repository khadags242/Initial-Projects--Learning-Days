# An employee qualifies for a performance bonus only if:
# - Their sales are ₹1,00,000 or more.
# - Their customer satisfaction rating is at least 4.5.
# Write a Python program that:
# 1. Initially sets bonus_eligible = False.
# 2. Asks the user to enter sales achieved.
# 3. Asks the user to enter their customer satisfaction rating.
# 4. Sets the flag to True only if both conditions are met.
# 5. Checks the flag separately and displays either:
#   - "Performance bonus approved!"
#   - "Performance bonus not approved!"
# Rules: Use a flag, if, and and. No loops or functions.

bonus_eligible = False

sales_input = int(input("Please input your sales achieved numbers: "))
cust_satisfaction = float(input("Please enter your customer satisfaction rationg: "))

if sales_input >= 100000 and cust_satisfaction >= 4.5:
    bonus_eligible = True
    
if bonus_eligible:
    print("Performance Bonus Approved!")
else:
    print("Performance Bonus Not Approved!")
