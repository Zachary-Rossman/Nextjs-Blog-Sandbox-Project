# List of dictionaries for practice
posts = [
    {"title": "Learning Python", "likes": 15, "published": True},
    {"title": "Building DevConnect", "likes": 25, "published": True},
    {"title": "Upcoming Project", "likes": 0, "published": False}
]

# Loop through the list of posts.
for post in posts:
    print(post)

# Use a conditional to display only published posts.
total_likes = 0

for post in posts:
    if not post["published"]:
        print()
    else:
        post_likes = (post["likes"])
        print(f"{post["title"]} - {post['likes']} likes")
        total_likes += post["likes"]
 

# Display the total after the loop finishes.
print(f"Total Likes: {total_likes}")
