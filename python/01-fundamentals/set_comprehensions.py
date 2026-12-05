# Data To Practice With
developers = [
    {"username": "alex", "language": "Python", "posts": 15},
    {"username": "chris", "language": "JavaScript", "posts": 25},
    {"username": "sam", "language": "Python", "posts": 8},
    {"username": "jordan", "language": "SQL", "posts": 30},
    {"username": "taylor", "language": "JavaScript", "posts": 12}
]


# Create a set containing the languages of developers with at least 20 posts.
# Print all four collections.

# Practice Set Comprehensions
developer_posts = {developer["username"]: developer["posts"] for developer in developers}
active_developers = {developer["username"]: developer["posts"] for developer in developers if developer["posts"] >= 20}
unique_languages = {developer["language"] for developer in developers}
active_developer_languages = {developer["language"] for developer in developers if developer["posts"] >= 20}

# Output
print(f"Developer Posts: {developer_posts}")
print(f"Active Developers: {active_developers}")
print(f"Unique Languages: {unique_languages}")
print(f"Active Developer Languages: {active_developer_languages}")
