# An employee is eligible for a monthly attendance bonus only if:
#   - They have completed at least 22 working days.
#   - They have no unauthorised absences.
# Write a program that:
# 1. Initially sets bonus_eligible = False.
# 2. Asks for the number of working days completed.
# 3. Asks whether the employee has any unauthorised absences (yes/no).
# 4. Changes the flag to True only if both conditions are satisfied.
# 5. Checks the flag and displays either:
#   - "Eligible for attendance bonus!"
#   - "Not eligible for attendance bonus!"

bonus_eligible = False

working_days = int(input("Please neter the number of working days completed: "))
abscences = input("Have yoy taken any unauthorised abscences (yes/no): ").lower()

if working_days >= 22 and abscences == "no":
    bonus_eligible = True

if bonus_eligible:
    print("Eligible for attendance bonus!")
else:
    print("Not eligible for attendance bonus!")
