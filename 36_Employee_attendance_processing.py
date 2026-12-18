# Write a Python program that:
# 1. Uses a loop to process 7 employees.
# 2. Asks for the number of days each employee was absent.
# 3. If an employee was absent for more than 5 days, skip further processing for that employee using continue.
# 4. For everyone else, display "Eligible for attendance review".
# 5. At the end, display how many employees were eligible for attendance review.
# Concepts you can use:
# - Variables and counters
# - input() and int()
# - if/else
# - Comparison operators
# - for and range()
# - continue

count = 0

for employees in range(1, 8):
    absents = int(input(f"\nEner the days of absentism Employee Number{employees}: "))
    if absents > 5:
        print("Not eligible for attendance review")
        continue
    else:
        print("Eligible for attendance review")
        count = count + 1

print(f"Employees eligible for attendance review: {count}")
print(f"Employees not elligible for attendance review: {7 - count}")
