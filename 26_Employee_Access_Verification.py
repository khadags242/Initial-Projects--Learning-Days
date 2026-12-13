# Write a Python program that:
# 1. Initially sets access_granted to False.
# 2. Asks the user to enter their employee ID.
# 3. If the employee ID is "EMP101", changes access_granted to True.
# 4. Asks the user to enter a security PIN.
# 5. If the PIN is "7890", keeps access granted.
# 6. If the PIN is incorrect, changes access_granted back to False.
# 7. At the end:
#   - If access_granted is True, print "Access granted".
#   - Otherwise, print "Access denied".

access_granted = False

employee_id = "EMP101"
employee_pin = 7890

access_granted = False

employee_id_input = input("Please enter your employee id: ")

if employee_id_input == employee_id:
    access_granted = True

employee_pin_input = input("Please enter your employee pin: ")

if employee_pin_input == employee_pin:
    access_granted = True
else:
    access_granted = False

if access_granted:
    print("Access Granted")
else:
    print("Access Denied")
