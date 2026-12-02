# Create Inputs
print("=== DevConnect Registration ===")
print()
first_name = input("Enter your first name: ")
last_name = input("Enter your last name: ")
username = input("Enter your username: ")
email = input("Enter your email: ")
current_programming_language = input("What is your current programming language? ")
completed_projects = int(input("How many projects have you completed? "))
hours_programming = float(input("How many hours have you spent programming? "))
print()

# Clean & Format
first_name = first_name.strip().capitalize()
last_name = last_name.strip().capitalize()
username = username.strip().lower()
email = email.strip().lower()
current_programming_language = current_programming_language.strip()

# Process Info
full_name = f"{first_name} {last_name}"

# Display Info
print("=== Account Summary ===")
print()

print(f"Full Name: {full_name}")
print(f"Username: {username}")
print("Username Length:", len(username))
print(f"Email: {email}")
print(f"Current Language: {current_programming_language}")
print(f"Completed Projects: {completed_projects}")
print(f"Programming Hours: {hours_programming:.2f}")
print()

print(f"Welcome to DevConnect, {full_name}")
