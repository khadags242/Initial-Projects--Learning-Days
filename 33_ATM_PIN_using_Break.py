# Quick reminder of the task:
# - Correct PIN: "2468"
# - Maximum 3 attempts
# - Ask for PIN inside a for loop
# - If correct, print "Access granted!" and use break to stop the loop
# - If all attempts are incorrect, print "Access denied!"

pin = "2468"
counter = 3

access_provided = False

for attempt in range(1, 4):
    user_input = input("Please enter PIN: ")
    if user_input == pin:
        access_provided = True
        break
    else:
        counter = counter - 1
        print(f"Unsuccessful attempt, you have have {counter} attempts left")


if access_provided:
    print("Access Granted")
else:
    print("Access Denied")
