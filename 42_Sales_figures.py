# Write a program that:
# 1. Processes 4 employees.
# 2. Collects sales figures for 3 months for each employee.
# 3. Calculates the total sales for each employee.
# 4. Counts how many months each employee achieved sales of ₹50,000 or more.
# 5. Displays each employee's total sales and the number of months they achieved the target.


for employee in range(1, 5):
    tot_sales = 0
    sales_more = 0
    print(f"\nSales performance for Employee Number{employee}")
    for month in range(1, 4):
        sales = float(input(f"Please enter your sales number for Month{month}: "))
        if sales >= 50000:
            sales_more = sales_more + 1
        tot_sales = tot_sales + sales

    print(f"Total Sales for Employee{employee} is: {tot_sales:,.2f}")
    print(f"The Sales made in 3 months exceeds or equals 50,000 {sales_more} times")
