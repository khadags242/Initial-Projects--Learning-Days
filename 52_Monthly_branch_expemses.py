# A company wants to analyse expenses across 6 branches.
# Write a Python program that:
# 1. Accepts expenses for 6 branches and stores them in a list.
# 2. Displays the total and average expense.
# 3. Displays the highest and lowest expense.
# 4. Displays the expenses in descending order.
# 5. Displays how many branches have expenses greater than ₹50,000.
# 6. Displays only the expenses of branches 2 through 5 (in their original input order).

expenses = []
tot_expenses = 0

counter = 1
expense_counter = 0

store_numbers = int(
    input("Please enter the number of stores you would like collect data for: ")
)

while counter <= store_numbers:
    store_expenses = int(
        input(f"Please enter the Expenses for Sotre number {counter}: ")
    )
    if store_expenses > 50000:
        expense_counter += 1

    expenses.append(store_expenses)
    counter += 1
    tot_expenses += store_expenses


print(f"The Total Expenses will be: {tot_expenses}")
print(f"Average Expense per store is: {tot_expenses / store_numbers}")
print(f"Value of Expenses by Branches 2 through 5 will be: {expenses[1:5]}")
print(f"Total expenses above 50000 are : {expense_counter}")

expenses.sort(reverse=True)
print(f"The Lowest Expenses across branch will be: {expenses[-1]}")
print(f"The Highest Expenses across branch will be: {expenses[0]}")
