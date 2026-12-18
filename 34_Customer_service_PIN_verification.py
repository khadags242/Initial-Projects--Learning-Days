# Write a Python program that:
# 1. Sets a correct PIN as "5678".
# 2. Allows the customer a maximum of 3 attempts.
# 3. Asks the customer to enter the PIN inside a loop.
# 4. If the PIN is correct, displays "Verification successful" and immediately exits the loop.
# 5. If all 3 attempts are incorrect, displays "Verification failed. Account locked."
# 6. Does not display the failure message after a successful attempt.
# Concepts you can use:
# - Variables and strings
# - input()
# - if/else
# - Comparison operators
# - for and range()
# - Counters
# - Boolean flags
# - break

pin = 5678
attempts = 3
verification = False

# user_input = int(input("Please enter the PIN: "))

for attempt in range(1, 4):
    if attempt == 1:
        user_input = int(input("Please enter the PIN: "))
    else:
        user_input = int(input("Please re-enter the PIN: "))

    if user_input == pin:
        verification = True
        break
    else:
        attempts = attempts - 1
        print(f"Invalid PIN! You have {attempts} attempt left. Please try again")
        # user_input = int(input("Please re-enter the PIN: "))

if verification:
    print("Verification successful!")
else:
    print("Verification failed. Account locked.")
