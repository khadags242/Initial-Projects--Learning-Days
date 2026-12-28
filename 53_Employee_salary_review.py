# A company wants to analyse the monthly salaries of 7 employees.
# Write a Python program that:
# 1. Accepts salaries for up to 7 employees and stores them in a list.
# 2. If salary is -1, stops accepting further entries using break.
# 3. If salary is 0, skips that employee using continue.
# 4. If salary is negative other than -1, displays an invalid entry message and skips it.
# 5. Calculates total salary and average salary of valid employees.
# 6. Displays the highest salary.
# 7. Counts how many employees earn more than ₹50,000.
# 8. Displays all accepted salaries in descending order.


salaries = []
employee = 1
total_sal = 0
count_50k = 0

count_of_employee = int(
    input("Please input the number of employees to be analysed (max 7): ")
)

while employee <= count_of_employee and employee <= 7:
    salary = int(input(f"Please input the salary for Employee number {employee}: "))

    if salary == -1:
        break

    elif salary == 0:
        employee += 1
        continue

    elif salary < 0:
        print("Invalid Salary entered!")
        employee += 1
        continue

    else:
        salaries.append(salary)
        total_sal += salary

        if salary > 50000:
            count_50k += 1

        employee += 1

print(f"\nTotal Salary = {total_sal:,.0f}")
print(f"Valid Employees = {len(salaries)}")

if len(salaries) > 0:
    print(f"Average Salary = {total_sal / len(salaries):,.0f}")

    salaries.sort(reverse=True)

    print(f"Highest Salary = {salaries[0]:,.0f}")
    print(f"Salaries in Descending Order = {salaries}")

else:
    print("No valid salaries were entered.")

print(f"{count_50k} employees earn more than ₹50,000")
