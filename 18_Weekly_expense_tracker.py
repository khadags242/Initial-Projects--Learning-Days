# Weekly expense tracker
# Imagine you want to track your daily expenses for five days.
# Write a program that:
# 1. Asks the user to enter their expenses for five consecutive days.
# 2. Calculates the total expenditure.
# 3. Calculates the average daily expenditure.
# 4. Displays both results.

days = ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday"]
total_expense = 0.0

for day in days:
    expense = float(input(f"Please input your expense for {day}: "))
    total_expense = expense + total_expense

average_expense = total_expense / len(days)


print(f"\nTotal Expense: {total_expense}")
print(f"Average Expense: {average_expense:.2f}")
