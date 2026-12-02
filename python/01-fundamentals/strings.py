# Part A - Messy Variables
first_name = " john "
last_name = " SMITH "
username = " Developer123 "
email = " DEVELOPER@EXAMPLE.COM "
bio = " I am learning Javascript "
hours_programming = 125.5678
developer_rating = 4.87654
published_posts = 15

# Part B - Clean & Format
first_name = first_name.strip().capitalize()
last_name = last_name.strip().capitalize()
username = username.strip().lower()
email = email.strip().lower()

# Define Concatted Variables
full_name = f"{first_name} {last_name}"
bio = bio.strip().replace("Javascript", "Python")

# Part C - Display Account
print("=== DevConnect Registration ===")
print()

print("First Name:", first_name)
print("Last Name:", last_name)
print("Full Name:", full_name)
print("Username:", username)
print("Username Length:", len(username))
print("Email:", email)
print("Bio:", bio)
print(f"Programming Hours: {hours_programming:.2f}")
print(f"Developer Rating: {developer_rating:.2f}")
print("Published Posts:", published_posts)
print()

print(f"{full_name} has successfully registered with DevConnect!")
