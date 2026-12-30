# A company has different incentive rates depending on employee performance.
# Write a function named calculate_incentive that:
# 1. Accepts two parameters: sales and incentive_rate.
# 2. If sales are ₹75,000 or above, applies an additional 2 percentage points to the supplied incentive rate.
# 3. Otherwise, uses the supplied incentive rate as it is.
# 4. Returns the incentive amount.
# Then:
# - Ask for monthly sales.
# - Ask for the standard incentive rate.
# - Call the function.
# - Display the incentive amount.


def calculate_incentive(sales, incentive_rate):
    if sales >= 75000:
        incentive_rate += 2

    incentive = sales * (incentive_rate / 100)
    return incentive


sales = int(input("Please enter monthly sales: "))
incentive_rate = float(input("Please enter incentive rate: "))

incentive_calc = calculate_incentive(sales, incentive_rate)

# Determine the rate used for display
if sales >= 75000:
    final_rate = incentive_rate + 2
else:
    final_rate = incentive_rate

print(f"\nIncentive Rate used: {final_rate}%")
print(f"Incentive = {incentive_calc:,.2f}")
