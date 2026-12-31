# A company calculates an employee's incentive and then determines their final payout.
# Write a program with two functions:
# Function 1: calculate_incentive(sales)
# - Calculates the incentive as a percentage of sales.
# - Sales below ₹50,000 → 5%
# - Sales from ₹50,000 to below ₹75,000 → 8%
# - Sales ₹75,000 or above → 12%
# - Returns the incentive amount and the rate used
# Function 2: calculate_payout(salary, incentive)
# - Calculates salary plus incentive.
# - Returns the final payout.
# Then:
# - Ask the user for monthly sales.
# - Ask for the employee's monthly salary.
# - Call the first function to calculate the incentive.
# - Use the returned incentive as an argument to the second function.
# - Display the incentive and final payout.


def calculate_incentive(sales):
    if sales >= 75000:
        rate = 12 / 100
    elif 50000 <= sales < 75000:
        rate = 8 / 100
    else:
        rate = 5 / 100
    incentive_amount = sales * rate
    return incentive_amount, rate


def calculate_payout(salary, incentive_amount):
    payout = salary + incentive_amount
    return payout


sales = int(input("Please enter your Monthly Sales: "))
salary = int(input("Please enter your Monthly Salary: "))

incentive_calc, rate = calculate_incentive(sales)
payout_calc = calculate_payout(salary, incentive_calc)

print(
    f"Total Payout is {payout_calc}, which includes Incentive of {incentive_calc} at Incentive rate of {rate:,.0%}"
)
