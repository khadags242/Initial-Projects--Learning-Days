# Write a Python program that:
# 1. Processes 4 employees.
# 2. For each employee, collects attendance for 5 working days.
# 3. Ask the user to enter attendance as:
#   - 1 = Present
#   - 0 = Absent
# 4. Calculate the total days present for each employee.
# 5. Display each employee's total attendance at the end of their 5 days.
# 6. If an employee was present for 4 or more days, display "Attendance Satisfactory".
# 7. Otherwise, display "Attendance Needs Improvement".

satisfactory = 0
needs_improvement = 0

for employee in range(1, 5):
    print(f"\nFor Employee{employee}")
    attendance = 0

    for days in range(1, 6):
        attendance_input = int(
            input(
                f"For Day{days}: Please enter your attendance (1- Present, 0- Absent): "
            )
        )
        attendance = attendance + attendance_input
    print(f"Employee{employee}: Your total attendance is {attendance}")
    if attendance >= 4:
        print("Attendance Satisfactory")
        satisfactory = satisfactory + 1
    else:
        print("Attendance Needs Improvement")
        needs_improvement = needs_improvement + 1
print(f'\nTotal Employees with "Satisfactory Attendance": {satisfactory}')
print(f'Total Employees "Needs Improvement": {needs_improvement}')
