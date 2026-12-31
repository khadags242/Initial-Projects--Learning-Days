# An online shopping app calculates the final bill.
# Write a function named calculate_bill(order_amount) that:
# 1. Calculates a discount:
#   - Order below ₹2,000 → 5%
#   - ₹2,000 to below ₹5,000 → 10%
#   - ₹5,000 or above → 15%
# 2. Calculates the final amount after discount.
# 3. Returns both the discount amount and the final amount.
# Then:
# - Ask the user for the order amount.
# - Call the function.
# - Unpack both returned values into separate variables.
# - Display the discount and final payable amount.


def calculate_bill(order_amount):
    if order_amount >= 5000:
        discount = 15 / 100
    elif 2000 <= order_amount < 5000:
        discount = 10 / 100
    else:
        discount = 5 / 100
    discount_amount = order_amount * discount
    payable_amount = order_amount - discount_amount

    return payable_amount, discount_amount


order_amount = float(input("Please enter your Order Amount: "))
payable_amount, discount_amount = calculate_bill(order_amount)

print(
    f"For Total Order Amount of {order_amount}, a Discount Amount of of {discount_amount:.0f} has been applied therefore the Total Payable amount is {payable_amount}"
)
