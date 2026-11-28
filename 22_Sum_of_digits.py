# Write a Python program that:
# 1. Asks the user to enter a positive whole number.
# 2. Calculates the sum of all its digits.
# 3. Displays the final sum.

# Asking the user to enter a possitive whole number
user_input = int(input("Please enter a possitive whole number: "))

sum = 0

while user_input != 0:
    rem2 = user_input % 10
    sum = sum + rem2
    user_input = user_input // 10


print(sum)
