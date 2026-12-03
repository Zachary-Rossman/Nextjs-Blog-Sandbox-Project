# Inputs
username = input("Create a username: ")
password = input("Create a password: ")
age = int(input("What is your age? "))
minimum_age = 18

# Clean Inputs
username = username.strip().lower()
password = password.strip()

# Booleans to determine values
username_valid_length = len(username) >= 5
pw_valid_length = len(password) >= 8
is_old_enough = age >= minimum_age
username_validated = username != "admin"

# Check Values With Booleans & Display Profile
if not username_valid_length:
    print("Username is too short")
elif not username_validated:
    print("Username reserved")
elif not pw_valid_length:
    print("Password is too short")
elif not is_old_enough:
    print("User too young")
else:
    print("Registration successful!")