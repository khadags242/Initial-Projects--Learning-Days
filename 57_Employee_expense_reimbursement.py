# 1. Defines a function named calculate_reimbursement that accepts one parameter: expense.
# 2. If the expense is ₹10,000 or more, reimbursement is 90% of the expense.
# 3. Otherwise, reimbursement is 100% of the expense.
# 4. Returns the reimbursement amount.
# 5. Uses the following predefined employee expense list:
# employee_expenses = [12000, 8500, 15000, 6500, 10000]


def calculate_reimbursement(employee_expense):
    if employee_expense >= 10000:
        reimbursement = employee_expense * (90 / 100)
    else:
        reimbursement = employee_expense * (100 / 100)
    return reimbursement


employee_expenses = [12000, 8500, 15000, 6500, 10000]
position = 1
total = 0

for employee_expense in employee_expenses:
    reimbursement_amount = calculate_reimbursement(employee_expense)
    print(
        f"Employee Reimbursement for Employee Number {position}= {reimbursement_amount:,.0f}"
    )
    position += 1
    total += reimbursement_amount

print(f"The total reimbursement paid for all employees is {total:,.0f}")
