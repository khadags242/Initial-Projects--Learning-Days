# A company calculates employee incentives based on monthly sales.
# Write a function named calculate_incentive that:
# 1. Accepts two parameters: sales and incentive_rate.
# 2. Calculates the incentive using the supplied rate.
# 3. Returns the incentive amount.
# Then:
# - Ask the user to enter monthly sales.
# - Ask the user to enter the incentive rate (as a percentage).
# - Call the function.
# - Display the calculated incentive.


def calculate_incentive(sales, incentive_rate):
    incentive = sales * (incentive_rate / 100)
    return incentive


sales = int(input("Please enter the Monthly sales number: "))
incentive_rate = int(input("Please enter the incentive rate: "))
incentive = calculate_incentive(sales, incentive_rate)

print(f"The incentive will be {incentive:,.0f}")
