# Data To Practice Nested Collections With
users = [
    {
        "username": "alex",
        "profile": {
            "city": "Chicago",
            "experience": 3
        },
        "skills": ["Python", "React"],
        "stats": {
            "posts": 15,
            "likes": 120
        }
    },
    {
        "username": "chris",
        "profile": {
            "city": "Miami",
            "experience": 5
        },
        "skills": ["JavaScript", "SQL"],
        "stats": {
            "posts": 25,
            "likes": 200
        }
    }
]

# Implementation

# Change Alex's city to "New York".
users[0]["profile"].update({"city": "New York"})
# print(users[0]["profile"]["city"])

# Add "SQL" to Alex's skills.
users[0]["skills"].append("SQL")
# print(users[0]["skills"])

# Increase Chris's likes by 50.
users[-1]["stats"]["likes"] += 50
# print(users[-1]["stats"]["likes"])

# Use a list comprehension to retrieve every user's city.
all_cities = [user["profile"]["city"] for user in users]
# print(all_cities)

# Use a dictionary comprehension to map usernames to their total likes.
total_likes = {user["username"]: user["stats"]["likes"] for user in users}
# print(total_likes)

# Use a for loop to display each user's username, city, skills, post count and likes.


# Output
print(f"Cities: {all_cities}")
print(f"User Likes: {total_likes}")
print()

for user in users:
    print(f"Username: {user["username"]}")
    print(f"City: {user["profile"]["city"]}")
    print(f"Skills: {user["skills"]}")
    print(f"Posts: {user["stats"]["posts"]}")
    print(f"Likes: {user["stats"]["likes"]}")
    print()
