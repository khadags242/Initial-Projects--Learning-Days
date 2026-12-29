# Write a function named calculate_incentive that:
# 1. Accepts one parameter: sales.
# 2. If sales are greater than or equal to ₹50,000, calculates 10% incentive.
# 3. Otherwise, calculates 5% incentive.
# 4. Returns the incentive.
# Then:
# 5. Use a for loop to process the employee sales list.
# 6. Call the function for each employee.
# 7. Print each employee's incentive.
# 8. Calculate and print the total incentive paid.


def calculate_incentive(sale):
    if sale >= 50000:
        incentive = sale * (10 / 100)
    else:
        incentive = sale * (5 / 100)
    return incentive


sales = []
total = 0
counter = 1


for sale_emp in range(1, 6):
    sale = int(input(f"Please input sales number for Employee {sale_emp}: "))
    sales.append(sale)

for sale in sales:
    incentive = calculate_incentive(sale)
    print(f"Total Incentive for Employee{counter} is {incentive:,.0f}")
    total += incentive
    counter += 1

print(f"\nTotal Incentive= {total}")
