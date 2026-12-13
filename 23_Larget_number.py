# Write a Python program that:
# 1. Asks the user to enter 5 numbers, one at a time.
# 2. Identifies the largest number entered.
# 3. Displays the largest number at the end.

counter = 1
user_input = int(input(f"Please input number{counter}: "))
counter = counter + 1

while counter <= 5:
    user_input2 = int(input(f"Please input number{counter}: "))
    if user_input < user_input2:
        user_input = user_input2

    counter = counter + 1
    
print(f"The largest number is {user_input}")
