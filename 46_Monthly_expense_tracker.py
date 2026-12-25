# Write a program that:
# 1. Processes expenses for a maximum of 7 days.
# 2. Asks the user to enter the expense amount for each day.
# 3. If the expense is -1, immediately stops further entry using break.
# 4. If the expense is 0, skips that day using continue.
# 5. If the expense is negative (other than -1), displays an invalid amount message and skips that day.
# 6. For valid expenses, adds the amount to the total expenditure and increments the number of days with expenses.
# 7. At the end, displays:
#   - Total expenditure
#   - Number of days with expenses
#   - Average daily expense across those days


day = 0
expense_days = 0
expenses_tot = 0

while day < 7:
    expenses = float(input("Please enter your expense for the day: "))
    day += 1

    if expenses == -1:
        break
    elif expenses == 0:
        continue
    elif expenses < 0 and expenses != -1:
        print("Invalid Amount")
    else:
        expenses_tot = expenses_tot + expenses
        expense_days += 1
        # day += 1

print(f"\nTotal Expenses= {expenses_tot}")
print(f"Number of daya with expenses={expense_days}")

if expense_days == 0:
    print("None of days have a valid expense, hence we wont have an average")
else:
    print(f"Average daily expense={expenses_tot / expense_days}")
