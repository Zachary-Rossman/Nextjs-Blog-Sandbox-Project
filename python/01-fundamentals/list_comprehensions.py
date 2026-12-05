# List Of Dictionaries To Use For Practice
posts = [
    {
        "title": "Learning Python",
        "likes": 15,
        "published": True
    },
    {
        "title": "Building DevConnect",
        "likes": 35,
        "published": True
    },
    {
        "title": "My First Draft",
        "likes": 0,
        "published": False
    },
    {
        "title": "Understanding Functions",
        "likes": 25,
        "published": True
    }
]

# List Comprehension Practice
all_titles = [post["title"] for post in posts]
published_posts = [post for post in posts if post["published"]]
popular_posts = [post["title"] for post in posts if post["likes"] >= 25]
doubled_likes = [post["likes"] *2 for post in posts]


# Output Filtered List
print(f"All Titles: {all_titles}")
print()
print(f"Published Posts: {published_posts}")
print()
print(f"Popular Post Titles: {popular_posts}")
print()
print(f"Doubled Likes: {doubled_likes}")
