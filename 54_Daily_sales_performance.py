# A company wants to analyse sales for up to 5 employees over 7 working days.
# Write a Python program that:
# 1. Accepts sales figures for each employee for 7 days.
# 2. If a daily sales figure is -1, stops entering sales for that employee and moves to the next employee.
# 3. If sales are 0, skips that day.
# 4. Rejects any other negative sales figure.
# 5. Calculates each employee's total sales for the days recorded.
# 6. Counts how many days each employee achieved sales greater than ₹40,000.
# 7. Displays the highest daily sale recorded across all employees.
# 8. Displays the overall sales total for all employees.


sales_comb = []
sales_all = 0


for employee in range(1, 6):
    sales_tot = 0
    sales_40k = 0
    print(f"\nThis is the data for Employee number {employee}")
    for days in range(1, 8):
        sales = int(input(f"Please enter your sales for Day{days}: "))
        if sales == -1:
            break
        elif sales == 0:
            continue
        elif sales < 0 and sales != -1:
            print("Invalid Entry. This will not be accepted in the analysis")
            continue
        else:
            sales_tot += sales
            sales_all += sales
            if sales > 40000:
                sales_40k += 1

            sales_comb.append(sales)
    print(
        f"\nThe total sales achieved by Employee Number {employee} is: {sales_tot:,.0f}"
    )
    print(
        f"Employee Number {employee} sales were greater than 40,000 for {sales_40k:,.0f} days"
    )

sales_comb.sort(reverse=True)

if len(sales_comb) > 0:
    print(f"The highest sales achieved within the group is {sales_comb[0]:,.0f}")
else:
    print("No valid sales were recorded.")

print(f"The Total Sales made by the group= {sales_all:,.0f}")
