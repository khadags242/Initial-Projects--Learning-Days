# A company has 4 employees, each reporting attendance for 5 working days.
# Write a Python program that:
# 1. Processes a maximum of 4 employees.
# 2. For each employee, accepts attendance status for 5 days (1 = Present, 0 = Absent).
# 3. If the user enters -1, immediately stops processing that employee's remaining days and moves to the next employee.
# 4. If the user enters 9, immediately stops processing the entire program using break.
# 5. Counts the number of days present for each employee.
# 6. If an employee is present for fewer than 3 days, displays "Attendance below requirement".
# 7. Otherwise, displays "Attendance satisfactory".
# 8. At the end, displays the total number of employees processed.


invalid = False
count = 0

for employee in range(1, 5):
    print(f"\n Data input for Employee number {employee}")
    present = 0
    absent = 0
    count += 1
    for days in range(1, 6):
        attendence_status = int(
            input(
                f"Please enter your attendance status for day {days} (1 for present and 0 for absent): "
            )
        )
        if attendence_status == 9:
            invalid = True
            count -= 1
            break
        elif attendence_status == -1:
            break
        elif attendence_status == 1:
            present += 1
            # count += 1
        elif attendence_status == 0:
            absent += 1
            # count += 1

    if invalid:
        break

    if present < 3:
        print("Attendance below requirement")
    else:
        print("Attendance satisfactory")

print(f"Total number of Employees processed: {count}")
