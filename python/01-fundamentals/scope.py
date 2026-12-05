# Global Variables
app_name = "DevConnect"
likes = 20
comments = 10

# Function For Practicing Scope
def calculate_total(likes, comments):
    total = likes + comments
    return total

# Call Function
total = calculate_total(50, 25)

print(f"Application: {app_name}")
print(f"Total Interactions: {total}")
print(f"Global Likes: {likes}")
print(f"Global Comments: {comments}")
