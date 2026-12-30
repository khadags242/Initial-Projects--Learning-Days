# A company wants to calculate employee bonuses based on monthly sales performance.

# Write a Python program that:
# 1. Defines a function named calculate_bonus that accepts one parameter: sales.
# 2. If sales are greater than or equal to ₹60,000, calculates a bonus of 12% of sales.
# 3. Otherwise, calculates a bonus of 5% of sales.
# 4. Returns the calculated bonus.
# 5. Asks the user to enter the monthly sales figures for 5 employees.
# 6. Stores each employee's sales figure in a list using append().
# 7. Uses a for loop to process the completed sales list.
# 8. Calls the calculate_bonus function for each employee.
# 9. Prints each employee's bonus, identifying the employee by number.
# 10. Calculates and prints the total bonus paid to all employees.
# 11. Counts and prints how many employees achieved sales of ₹60,000 or more.


def calculate_bonus(sales):
    if sales >= 60000:
        bonus = sales * (12 / 100)
    else:
        bonus = sales * (5 / 100)

    return bonus


sales_employee = []
emp_count = 1
count = 0
tot_bonus = 0

for emp in range(1, 6):
    sales = int(input(f"Please input the Sales achived by Employee {emp}: "))
    sales_employee.append(sales)


for sales in sales_employee:
    if sales >= 60000:
        count += 1

    bonus_calc = calculate_bonus(sales)
    print(f"Total Bonus for Employee {emp_count} is {bonus_calc:,.0f}")
    emp_count += 1
    tot_bonus += bonus_calc

print(f"Total Employees achieveing sales greater than 60,000 is {count}")
print(f"Bonus released for Employees is: {tot_bonus:,.0f}")
