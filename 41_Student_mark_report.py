# Write a Python program that:
# 1. Processes 3 students.
# 2. For each student, asks for marks in 4 subjects.
# 3. Calculates the total marks for each student.
# 4. Displays the total marks after entering all 4 subjects.


for student in range(1, 4):
    print(f"\nMarks for Student {student}")
    total = 0
    for marks in range(1, 5):
        input_marks = float(input(f"Please enter mark obtained Subject{marks}: "))
        total = total + input_marks
    print(f"Total Marks for student{student} is {total}")
