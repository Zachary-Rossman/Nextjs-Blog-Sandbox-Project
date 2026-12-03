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

# Display Profile
print()
print(f"Valid Username Length: {username_valid_length}")
print(f"Valid Password Length: {pw_valid_length}")
print(f"Valid Age: {is_old_enough}")
print(f"Username Available: {username_validated}")