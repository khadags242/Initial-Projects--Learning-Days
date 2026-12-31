# Write calculate_expense(expense) that:
# 1. Calculates a 5% service charge on the expense.
# 2. Calculates the total expense including the service charge.
# 3. Returns both the service charge and total expense.

# Part 2 — Main program
# 1. Ask the user to enter expenses for 4 activities.
# 2. Store each expense in a list using append().
# 3. Loop through the list and call calculate_expense() for each expense.
# 4. Unpack both returned values.
# 5. Display the original expense, service charge and total for each activity.
# 6. Calculate and display the combined total expense for all four activities.


def calculate_expense(expense):
    service_charge = (5 / 100) * expense
    total_expense = expense + service_charge
    return total_expense, service_charge


expenses = []
combined_expense = 0
count = 1

for activities in range(1, 5):
    activity_expense = float(
        input(f"Please enter your Expense for Activity number {activities}: ")
    )
    expenses.append(activity_expense)

for expense in expenses:
    total_expense, service_charge = calculate_expense(expense)

    print(f"\nExpense for Activity number {count}       : {expense}")
    print(f"Applicable Service Charge                 : {service_charge}")
    print(f"Total Expense for Activity number {count}   : {total_expense}")
    combined_expense += total_expense
    count += 1

print(f"\nTotal Overall Expense= {combined_expense}")
