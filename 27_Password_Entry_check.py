# 1. Ask the user to enter a password.
# 2. If the password is "Python123", change authenticated to True.
# 3. Check the flag and display either:
#   - "Login successful!"
#   - "Incorrect password!"

user_authentication = False

password_correct = "Python123"

user_input = input("Please enter the password: ")

if user_input == password_correct:
    user_authentication = True

if user_authentication:
    print("Login successful")
else:
    print("Login unsuccessful")
