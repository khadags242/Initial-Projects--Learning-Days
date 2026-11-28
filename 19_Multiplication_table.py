# Asks the user to enter a number.
# Displays the multiplication table for that number, from 1 to 10.
# Uses a for loop and range()

# Asking the user to enter a number
user_input = int(input("\nPlease enter the number for Multiplication Table Build: "))

# Building the multiplication table & producing output

for i in range(1, 11):
    output = user_input * i
    print(f"{user_input} * {i}= {output}")