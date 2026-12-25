# A company has 3 branches, each reporting sales for 4 days.
# Write a Python program that:
# 1. Processes all 3 branches.
# 2. For each branch, accepts sales figures for 4 days.
# 3. Calculates the total sales for each branch.
# 4. Counts how many days had sales greater than ₹50,000.
# 5. Calculates the overall sales across all 3 branches.
# 6. Displays the total sales and qualifying-day count for each branch, followed by the overall sales.

count = 0
sales_overall = 0

for branches in range(1, 4):
    print(f"\nFor Branch {branches}")
    sales_tot = 0
    count = 0

    for sales in range(1, 5):
        sale = int(input(f"Please input sales for Day{sales}: "))
        if sale > 50000:
            count += 1

        sales_tot += sale
    sales_overall += sales_tot

    print(f"Total Sales is {sales_tot:,.0f}")
    print(f"Total days for which Sales>50000 is {count}")
print(f"\nOverall sales is {sales_overall:,.0f}")
