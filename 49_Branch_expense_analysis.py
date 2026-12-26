# Write a program that:
# 1. Calculates the total expenses.
# 2. Counts how many expenses are greater than ₹20,000.
# 3. Calculates the average expense.
# 4. Displays all three results.


branch_expense = []
total = 0
count = 0

for input_value in range(1, 7):
    expense_input = int(
        input(f"Please input the Branch expense for Branch number {input_value}: ")
    )
    branch_expense.append(expense_input)

# print(branch_expense)

for expense in branch_expense:
    total += expense
    if expense > 20000:
        count += 1


print(f"\nTotal expense: {total:,.0f}")
print(f"{count} Expenses are >20000")
print(f"Average expense is {total / len(branch_expense):,.2f}")
