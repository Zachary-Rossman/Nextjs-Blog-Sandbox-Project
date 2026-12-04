# Tuple For Practice
roles = ("admin", "moderator", "developer", "guest")

# Practice With Tuple
first_role = roles[0]
last_role = roles[-1]
roles_length = len(roles)

admin, moderator, developer, guest = roles

# Display Output
print(f"First Role: {roles[0]}")
print(f"Last Role: {roles[-1]}")
print(f"Total Roles: {roles_length}")

print()
role_input = input("Enter a role: ")
role_input = role_input.lower()

if role_input not in roles:
    print("Invalid Role")
else:
    print("Valid Role")
