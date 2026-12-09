# Collection For Practicing Exception Handling
posts = {
    1: {
        "title": "Learning Python",
        "author": "developer123",
        "stats": {
            "likes": 25,
            "comments": 10,
        },
    },
    2: {
        "title": "Understanding Packages",
        "author": "developer456",
        "stats": {
            "likes": 40,
            "comments": 15,
        },
    },
}

def get_post_by_id(posts, post_id):
    if post_id <= 0:
        raise ValueError("Post ID must be positive.")
    return posts[post_id]

if __name__ == "__main__":
        try:
            post_id = int(input("Enter Post ID: "))
            print()
            post = get_post_by_id(posts, post_id)       
        except ValueError:
            print("Value Error")
        except KeyError:
            print("Key Error: Post Not Found")
        else:
            print(f"Title: {post["title"]}")
            print(f"Author: {post["author"]}")
            print(f"Likes: {post["stats"]["likes"]}")
            print(f"Comments: {post["stats"]["comments"]}")
            print()
        finally:
            print("Post retrieval finished")
    