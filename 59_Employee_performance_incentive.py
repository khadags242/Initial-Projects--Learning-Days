# A company wants to calculate performance incentives based on monthly sales.
# Write a Python program that:
# 1. Defines a function named calculate_incentive accepting one parameter: sales.
# 2. Calculates the incentive according to these rules:
# Monthly sales	                            Incentive rate
#   ₹1,00,000 or more	                    15%
#   ₹75,000 or more but below ₹1,00,000	    12%
#   ₹50,000 or more but below ₹75,000	    8%
#   Below ₹50,000	                        5%
# 3. Returns the calculated incentive.
# 4. Asks the user to enter monthly sales figures for 6 employees.
# 5. Stores the figures in a list using append().
# 6. Uses a separate for loop to process the completed list.
# 7. Calls the function for each employee.
# 8. Prints each employee's sales and calculated incentive.
# 9. Calculates and prints the total incentives paid.
# 10. Counts and prints how many employees achieved sales of ₹75,000 or more.


def calculate_incentive(sales):
    if sales >= 100000:
        incentive = sales * (15 / 100)
    elif 75000 <= sales < 100000:
        incentive = sales * (12 / 100)
    elif 50000 <= sales < 75000:
        incentive = sales * (8 / 100)
    elif sales < 50000:
        incentive = sales * (5 / 100)

    return incentive


sales_employee = []
count_emp = 1
incentive_tot = 0
count_75k = 0

for employees in range(1, 7):
    sales = int(input(f"Please input Sales figures for Employee {employees}: "))
    sales_employee.append(sales)

for sales in sales_employee:
    if sales >= 75000:
        count_75k += 1

    incentive_employee = calculate_incentive(sales)
    print(
        f"Total sales for Employee {count_emp} is {sales}. Incentive therefore is {incentive_employee:,.0f}"
    )
    count_emp += 1
    incentive_tot += incentive_employee

print(f"Total Incentive released will be {incentive_tot:,.0f}")
print(f"Total Employees achieving sales greater than or equal to 75,000 is {count_75k}")
