# Imports
from blog.posts import create_post
from blog.stats import calculate_interactions

# Data
posts = [
    {
        "title": "Test Post",
        "author": "TestUSER123",
        "stats": {
            "likes": 25,
            "comments": 12
        }
    },
]

if __name__ == "__main__":
    author = input("Input your username: ")
    title = input("Input a post title: ")

    likes = 0
    comments = 0
    
    new_post = create_post(title, author)

    if new_post is None:
        print("Post creation failed.")
    else:
        posts.append(new_post)
        print(new_post)

    for post in posts: 
        likes += post["stats"]["likes"]
        comments += post["stats"]["comments"]

    total_interactions = calculate_interactions(likes, comments)

    print(f"Total Interactions: {total_interactions}")
