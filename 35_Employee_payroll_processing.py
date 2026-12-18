# Write a Python program that:
# 1. Processes a maximum of 5 employees.
# 2. For each employee, asks for their monthly salary.
# 3. If the salary entered is 0, immediately stops processing further employees.
# 4. Salaries below ₹15,000 should be classified as "Below threshold".
# 5. Salaries of ₹15,000 or more should be classified as "Eligible for processing".
# 6. At the end, displays the total number of employees processed (excluding the employee whose salary was entered as 0).
# Concepts you can use:
# - Variables and counters
# - input() and type conversion
# - if/elif/else
# - Comparison operators
# - for and range()
# - break

count_emp = 5
count_emp0 = 0
count_emp15 = 0
count_emp16 = 0

# eligible = False


for employee in range(1, 6):
    salary_input = float(input(f"Please enter your salary employee {employee}:  "))
    if salary_input == 0:
        count_emp0 = count_emp0 + 1
        break
    else:
        if salary_input < 15000:
            count_emp15 = count_emp15 + 1

        else:
            count_emp16 = count_emp16 + 1
            # eligible = True

print(f"Total number of employees processesd= {count_emp15 + count_emp16}")
print(f"Total number of employees entering 0= {count_emp0}")
print(f"Below Threshold employees: {count_emp15}")
print(f" Eligible for processing employees: {count_emp16}")
