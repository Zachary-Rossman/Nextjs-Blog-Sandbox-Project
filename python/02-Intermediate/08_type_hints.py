from typing import TypedDict

class PostStats(TypedDict):
    likes: int
    comments: int

class Post(TypedDict):
    title: str
    author: str
    stats: PostStats
    published: bool

def create_post(title: str, author: str) -> Post | None:
    # Initialize likes and comments to zero and published to False
    likes = 0
    comments = 0
    published = False
     
    # Clean the title and normalize the author
    title = title.strip()
    author = author.strip().lower()

    # Return None if either value is blank
    if title == "":
        return None

    if author == "":
        return None

    post: Post = {
    "title": title,
    "author": author,
    "stats": {
        "likes": likes,
        "comments": comments,
    },
    "published": published,
    }

    return post

def calculate_interactions(post: list[Post]) -> int:
    return post["stats"]["likes"] + post["stats"]["comments"]

def get_published_posts(posts: list[Post]) -> list[Post]:
    # Accept a list of post dictionaries and return only those whose published value is True
    return [post for post in posts if post["published"]]
            
if __name__ == "__main__":
    print("=== Typed Blog Utilities ===")
    print()

    posts: list[Post] = []

    post1 = create_post("Learning Python", "developer123")
    post2 = create_post("Learning SQL", "developer456")

    if post1 is not None:
        post1["stats"]["likes"] = 10
        post1["stats"]["comments"] = 15
        post1["published"] = True

        posts.append(post1)

    if post2 is not None:
        posts.append(post2)

    # Call other 2 functions and display results
    published_post = get_published_posts(posts)

    print("=== Typed Blog Utilities ===")
    print()

    print(f"Total Posts: {len(posts)}")
    print()

    for post in posts:
        total_interactions = calculate_interactions(post)
    
        print(f"Title: {post["title"]}")
        print(f"Author: {post["author"]}")
        print(f"Likes: {post["stats"]["likes"]}")
        print(f"Comments: {post['stats']["comments"]}")
        print(f"Total Interactions: {total_interactions}")
        print(f"Published: {post["published"]}")
        print()

    published_posts = get_published_posts(posts)

    print("=== Published Posts ===")
    print()

    for post in published_posts:
        print(post["title"])

    print()
    print(f"Total Published Posts: {len(published_post)}")
