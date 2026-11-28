# Count the number of digits
# Write a Python program that:
# 1. Asks the user to enter a positive whole number.
# 2. Counts how many digits the number contains.
# 3. Displays the digit count.

# Asking the user for possitive whole number

user_input = int(input("Please enter a possitive whole number: "))

quot = user_input // 10
counter = 1

while quot != 0:
    quot = quot // 10
    counter = counter + 1

print(f"Total number of digits= {counter}")
