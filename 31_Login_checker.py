# Write a program that:
# 1. Sets authenticated = False.
# 2. Sets the correct password as "Python123".
# 3. Gives the user three attempts to enter the password using a for loop.
# 4. If the entered password matches, changes authenticated to True.
# 5. After the loop finishes, checks the flag separately:
#   - If True, print "Login successful!"
#   - Otherwise, print "Account access denied!"
# No need to use break or continue yet. We'll learn those separately.

authenticated = False
correct_password = "Python123"
counter = 3

user_input = input(f"Please enter your password (you have {counter} attempts): ")
counter = counter - 1

while user_input != correct_password and counter > 0:
    user_input = input(f"Please enter your password (you have {counter} attempts): ")
    counter = counter - 1

if user_input == correct_password:
    authenticated = True

if authenticated:
    print("Login Successful!")
else:
    print("Account Access Denied!")
