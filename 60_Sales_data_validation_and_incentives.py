# A company wants to calculate employee incentives, but it needs to ensure that the sales figures entered are valid.
# Write a Python program that:
# 1. Defines a function named calculate_incentive(sales):
# - Sales of ₹75,000 or more: 12% incentive.
# - Sales of ₹50,000 or more but below ₹75,000: 8% incentive.
# - Sales below ₹50,000: 5% incentive.
# - Returns the calculated incentive.
# 2. Collects sales figures for 5 employees.
# 3. Validates each entry:
# - Negative sales figures are invalid.
# - Zero sales is valid.
# - If an invalid negative figure is entered, ask the user to enter it again.
# - Do not move to the next employee until a valid figure is entered.
# 4. Stores the five valid sales figures in a list using append().
# 5. Uses a separate for loop to process the completed list.
# 6. Calls the incentive function for each employee.
# 7. Prints each employee's sales and incentive.
# 8. Calculates and prints the total incentive paid.
# 9. Counts and prints how many employees achieved sales of ₹75,000 or more.


def calculate_incentive(sales):
    if sales >= 75000:
        incentive = sales * (12 / 100)
    elif 50000 <= sales < 75000:
        incentive = sales * (8 / 100)
    elif 0 <= sales < 50000:
        incentive = sales * (5 / 100)

    return incentive


sales_tot = []
emp_num = 1
tot_incentive = 0
count_75k = 0

for employee in range(1, 6):
    employee_sales = int(input(f"Please enter Sales for Employee number {employee}: "))
    while employee_sales < 0:
        print("Sales Number cannot be -ve. Please try again")
        employee_sales = int(
            input(f"Please re- enter Sales for Employee number {employee}: ")
        )

    sales_tot.append(employee_sales)

for sales in sales_tot:
    if sales >= 75000:
        count_75k += 1
    employee_incentive = calculate_incentive(sales)
    print(
        f"Total Sales for Employee Number {emp_num} is {sales:,.0f}. Therefore his incentive calculated is {employee_incentive:,.0f}"
    )
    tot_incentive += employee_incentive
    emp_num += 1

print(f"\nIncentive paid= {tot_incentive:,.0f}")
print(f"Total Employees achieving 75,000 in sales or more are {count_75k} ")
