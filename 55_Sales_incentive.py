# 1. Defines a function named calculate_incentive accepting two parameters: sales and target.
# 2. If sales are greater than or equal to the target, incentive is 10% of sales.
# 3. Otherwise, incentive is 5% of sales.
# 4. Returns the calculated incentive.
# 5. Uses a for loop with range() to process 5 employees.
# 6. Accepts sales and target figures for each employee.
# 7. Calls the function for each employee.
# 8. Prints each employee's incentive.
# 9. Calculates and prints the total incentives paid to all 5 employees.


def sales_incentive(sales, target):
    if sales >= target:
        incentive = (10 / 100) * sales
    else:
        incentive = (5 / 100) * sales

    return incentive


incentive_tot = 0

for employee in range(1, 6):
    sales = int(input(f"Please input the sales for Emp {employee}: "))
    target = int(input(f"Please input the target for Emp {employee}: "))

    incentive = sales_incentive(sales, target)

    print(f"Incentive for Employee {employee} is: {incentive:,.0f}")

    incentive_tot += incentive

print(f"Total Incentive paid= {incentive_tot:,.0f}")
