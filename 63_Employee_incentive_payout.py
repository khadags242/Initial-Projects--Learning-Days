# A company calculates an employee's incentive and then determines their final payout.
# Write a program with two functions:
# Function 1: calculate_incentive(sales, incentive_rate)
# - Calculates the incentive as a percentage of sales.
# - Returns the incentive amount.
# Function 2: calculate_payout(salary, incentive)
# - Calculates salary plus incentive.
# - Returns the final payout.
# Then:
# - Ask the user for monthly sales.
# - Ask for the incentive rate.
# - Ask for the employee's monthly salary.
# - Call the first function to calculate the incentive.
# - Use the returned incentive as an argument to the second function.
# - Display the incentive and final payou


def calculate_incentive(sales, incentive_rate):
    incentive = sales * (incentive_rate / 100)
    return incentive


def calculate_payout(salary, incentive):
    payout = salary + incentive
    return payout


sales = int(input("Please enter your Monthly Sale value: "))
incentive_rate = float(input("Please enter the Incentive Rate: "))
salary = int(input("Please enter your Monthly Salary: "))

incentive_calc = calculate_incentive(sales, incentive_rate)
payout_calc = calculate_payout(salary, incentive_calc)

print(
    f"The incentive will be {incentive_calc:,.0f} and the payout will be {payout_calc:,.0f}"
)
