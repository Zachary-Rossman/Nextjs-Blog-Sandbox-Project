users = [
    {"username": "developer123", "language": "Python", "likes": 10, "comments": 8},
    {"username": "dev", "language": "Javascript", "likes": 25, "comments": 11}
]

# Functions
def display_profile(username, language, likes):
     print(f"{username} - {language} - {likes}")

def validate_username(username):
     if len(username) < 5:
          return "Invalid username"
     else:
          return "Valid username"

def create_profile(username, language, likes):
     return {
          "username": username,
          "language": language,
          "likes": likes
     }

def calculate_interactions(likes, comments):
     return likes + comments

def check_username(username):
    if len(username) < 5:
        print("Username is too short.")
    else:
        print("Username is valid.")

# Call Functions
for user in users:
     display_profile(user["username"], user["language"], user["likes"])

     validated_username = validate_username(user["username"])
     print(validated_username)

     new_profile = create_profile(user["username"], user["language"], user["likes"])
     print(new_profile)

     total = calculate_interactions(user["likes"], user["comments"])
     print(f"Total Interactions: {total}")


check_username("developer123")
check_username("dev")
