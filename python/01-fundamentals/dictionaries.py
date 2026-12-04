# Dictionary To Practice With
profile = {
    "username": "developer123",
    "display_name": "John Smith",
    "skills": ["React", "Next.js", "JavaScript"],
    "post_count": 10,
    "is_admin": False
}

# Update Display Name
profile.update({"display_name": "Zachary Rossman"})

# Add an email address to dictionary
profile.update({"email": "email@test.com"})
profile["email"] = "email@test.com"

# Increment post count by one
profile["post_count"] += 1

# Add Python to existing skills list
profile["skills"].append("Python")

# Remove the is_admin entry
profile.pop("is_admin")

# Use .get() to retrieve a nonexistent bio with a fallback message
print(profile.get("bio", "No bio provided"))

# Use a conditional to determine whether the email key exists
if "email" not in profile:
    print("No email found")
else: 
    print("Email exists")

# Display the updated dictionary
print(profile)
