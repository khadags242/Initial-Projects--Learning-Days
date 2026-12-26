# Write a program that:
# 1. Accepts salaries for 6 employees and stores them in a list.
# 2. Displays the total and average salary.
# 3. Displays the highest and lowest salary.
# 4. Asks the user to enter a salary and tells them how many employees earn exactly that amount.
# 5. Displays the index of the first occurrence of that salary.

count_emp = int(
    input("input the number of employee you would like to store salary info for: ")
)

employee_salary = []
count = 1
total = 0

while count <= count_emp:
    salary = int(input(f"Please enter the salary for Employee number {count}: "))
    employee_salary.append(salary)
    total += salary
    count += 1

employee_salary.sort()
highest = employee_salary[-1]
lowest = employee_salary[0]

print(f"\nTotal Employee Salary will be {total:,.0f}")
print(f"Average Employee Salary is {total / count_emp:,.2f}")
print(f"Highest Salary is {highest:,.0f}")
print(f"Lowest Salary is {lowest:,.0f}")

salary_check = int(input("Please enter the amount you will like to check: "))
occurance = employee_salary.count(salary_check)
first = employee_salary.index(salary_check)

print(f"{salary_check} occurs for {occurance} employees")
print(f"{salary_check} occurs at position {first} for first time")
