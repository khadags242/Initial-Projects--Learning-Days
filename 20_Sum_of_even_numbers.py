# Sum of even numbers
# Write a program that:
# 1. Asks the user to enter a number.
# 2. Calculates the sum of all even numbers from 1 up to and including that number.
# 3. Displays the final sum.
# 4. Uses a for loop and range().

# Asking the user to enter a number
user_input = int(input("Please enter a number: "))
sum = 0

# checking if the number entered is even or odd and then acting accordingly
if user_input % 2 == 0:
    for i in range(user_input, 0, -2):
        sum = i + sum
else:
    for i in range(user_input - 1, 0, -2):
        sum = i + sum

print(sum)
