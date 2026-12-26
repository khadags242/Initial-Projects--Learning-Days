# You have been asked to analyse the monthly salaries of six employees.
# Write a Python program that:
# 1. Accepts the salaries of six employees from the user.
# 2. Stores all salaries in a list called employee_salary.
# 3. Calculates the total salary expenditure.
# 4. Finds the highest salary.
# 5. Finds the lowest salary.
# 6. Calculates the average salary.
# 7. Displays all four results.

employee_salary = []
total = 0

for employee in range(1, 7):
    salary = int(input(f"Please enter salary for Employee Number {employee}: "))
    total += salary
    employee_salary.append(salary)

employee_salary.sort()
length = len(employee_salary)


print(f"\nThe Total Salary is {total:,.0f}")
print(f"The Average Salary is {total / length:,.0f}")
print(f"The Highest Salary is {employee_salary[-1]}")
print(f"The Lowest Salary is {employee_salary[0]}")
