# Write a Python program that:
# 1. Processes a maximum of 10 employees.
# 2. Asks each employee for their performance score (0–100).
# 3. If the score is -1, immediately stops processing further employees using break.
# 4. If the score is below 40, displays "Not Eligible" and skips further processing for that employee using continue.
# 5. If the score is 40 or above, displays "Eligible".
# 6. Counts the total eligible employees.
# 7. At the end, displays the total eligible employees.
# Concepts you can use:
# - for and range()
# - if / elif / else
# - break and continue
# - Counters
# - input() and int()

employee_40l = 0
employee_40h = 0


for employee in range(1, 11):
    employee_score = float(
        input(f"Please enter performance score for Employee Number{employee}: ")
    )

    if employee_score == -1:
        break
    elif employee_score < 40:
        print(f"Score for Employee Number{employee} is not Eligible")
        employee_40l += 1
        continue
    else:
        print(f"Score for Employee Number{employee} is Eligible")
        employee_40h += 1

print(f"Total Eligible employees: {employee_40h}")
print(f"Total employee Not Eligible: {employee_40l}")
