# 1. Processes a maximum of 5 employees using a for loop.
# .2. Asks each employee for their hours worked in a week.
# 3. If the hours entered are negative, displays an error and skips that employee using continue.
# 4. Normal pay is ₹500 per hour for the first 40 hours.
# 5. Hours beyond 40 are paid at ₹750 per hour.
# 6. Calculates and displays each employee's weekly pay.
# 7. Calculates the total payroll for all valid employee entries.
# 8. Counts how many employees worked overtime.

employee_overtime = 0
total_payroll = 0

for employee in range(1, 6):
    hours_worked = int(
        input(
            f"\nFor Employee{employee}, please input the Total Number of Hours worked: "
        )
    )

    if hours_worked < 0:
        continue
    elif hours_worked > 40:
        total_charges = 500 * 40 + (hours_worked - 40) * 750
        employee_overtime += 1

    elif hours_worked <= 40:
        total_charges = 500 * hours_worked

    total_payroll = total_payroll + total_charges

    print(f"Total hours worked by Employee{employee}: {hours_worked}")
    print(f"Total Payable for Employee{employee}is: {total_charges:,.2f}")

print(f"\nTotal number of employees who worked overtime is: {employee_overtime}")
print(f"Total payroll will be: {total_payroll:,.2f}")
