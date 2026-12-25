# 1. Repeatedly asks the user to enter a withdrawal amount using a while loop.
# 2. If the user enters 0, stops accepting transactions using break.
# 3. If the amount is negative, displays an error and skips that transaction using continue.
# 4. If the amount exceeds the available balance, displays an insufficient balance message.
# 5. Otherwise, deducts the amount from the balance.
# 6. Keeps track of the number of successful withdrawals.
# 7. Calculates the total amount withdrawn.
# 8. When the loop ends, displays:
#   - Number of successful withdrawals
#   - Total amount withdrawn
#   - Remaining account balance

success = 0
total_withdrawan = 0
existing_bal = 2000

while True:
    user_input = int(input("Please enter the amount to be withdrawan: "))

    if user_input == 0:
        break
    elif user_input < 0:
        print("Invalid withdrawal amount!!")
        continue
        # user_input = int(input("Please re- enter the amount to be withdrawan: "))
    elif user_input > existing_bal:
        print("Insufficient Balance")
        continue
    else:
        existing_bal = existing_bal - user_input
        # user_input=int(input("Please enter any more amount to be withdrawan: "))
        success += 1
        total_withdrawan = total_withdrawan + user_input

print(f"Number of successfull Withdrawals= {success}")
print(f"Total amount withdrawn: {total_withdrawan}")
print(f"Remaining Account Balance: {existing_bal: ,.2f}")
