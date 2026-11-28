# The banking transaction problem
# 1. Your starting bank balance is ₹25,000.
# Write a program that:
# 1. Asks the user whether they want to deposit or withdraw.
# 2. Asks for the transaction amount.
# 3. If depositing, the amount must be greater than zero.
# 4. If withdrawing, the amount must be greater than zero and cannot exceed the available balance.
# 5. Displays the updated balance if the transaction is successful.
# 6. Displays an appropriate error message otherwise.
# Constraints- Use if, elif and else.

# Defining the starting Money Problem

moneyinbank = 25000

user_input = input("Please enter transaction type (Deposit/ Withdraw: ").lower()


if user_input == "deposit":
    user_input_deposit = float(input("Please enter deposit amount: "))
    if user_input_deposit > 0:
        balance = moneyinbank + user_input_deposit
        print(f"The new balance in account is {balance}")
    else:
        print("You have entered a wrong input")

elif user_input == "withdraw":
    user_input_withdraw = float(input("Please ente the withdrawal amount: "))
    if user_input_withdraw > 0:
        if user_input_withdraw > moneyinbank:
            print("You have low balance!")
        else:
            balance = moneyinbank - user_input_withdraw
            print(f"Withdrawal successfull!! Your new balance is {balance}")
    else:
        print("You have entered a wrong input!")


else:
    print("You have entered a wrong option!!")
