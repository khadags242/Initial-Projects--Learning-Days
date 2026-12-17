# 1. Asks the user to enter expenses for five days.
# 2. Stores each expense in a list.
# 3. Calculates the total expenditure.
# 4. Identifies the highest daily expense.
# 5. Counts how many days you spent more than ₹1,000.
# 6. Displays all three results.

expenses = []
counter = 0

for days in range(1, 6):
    user_expense = float(input(f"Please enter your expense for {days}: "))
    expenses.append(user_expense)
    if user_expense > 1000:
        counter = counter + 1

total_expenses = sum(expenses)
highest = max(expenses)
highest_position = expenses.index(highest)

print(f"Total expenses for 5 days is: {total_expenses}")
print(f"The highest expense incurred is {highest} on day number {highest_position}")
print(f"Total number of days when expenses is greater than 1000 is {counter}")
