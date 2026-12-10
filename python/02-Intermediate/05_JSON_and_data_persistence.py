import json
from pathlib import Path

FILE_PATH = Path(__file__).resolve().parent / "blog_posts.json"

def load_posts(file_path):
    try:
        # Open JSON file in read mode
        with open(file_path, "r", encoding="utf-8") as file:
            return json.load(file)
    except FileNotFoundError:
        return[]

def save_posts(file_path, posts):
    with open(file_path, "w", encoding="utf-8") as file:
        json.dump(posts, file, indent=4)

def create_post(title, author):
    # Return a dictionary with the following structure:
    post = {
        "title": title,
        "author": author,
        "stats": {
            "likes": 0,
            "comments": 0
        },
        "published": False
    }

    return post

if __name__ == "__main__":
    try:
        posts = load_posts(FILE_PATH)
    except json.JSONDecodeError:
        print("The JSON file contains invalid data.")
        raise SystemExit(1)
    
    print("=== Persistent Blog Manager ===")
    print()

    while True:
        print("1. Create a post")
        print("2. View all posts")
        print("3. Exit")
        print()

        # Collect user selection
        user_selection = input("Select an option: ")
        print()

        # Evaluate Selection
        if user_selection == "1":
            title = input("Enter title: ").strip()
            author = input("Enter author: ").strip().lower()
            print()

            # Validate title is not left blank
            if title == "":
                print("Title cannot be left blank.")
                print()
            else:
                # Validate author is long enough
                if len(author) < 5:
                    print("Username needs to be at least 5 characters long.")
                    print()
                else:
                    # Create the post
                    post = create_post(title, author)

                    # Append to existing posts
                    posts.append(post)

                    # Use created post to save to json
                    save_posts(FILE_PATH, posts)
        elif user_selection == "2":
            # Validate there is data
            if not posts:
                print("No data to display.")
                print()
            else:
                for post in posts:
                    print("=== All Posts ===")
                    print()
                    print(f"Title: {post["title"]}")
                    print(f"Author: {post["author"]}")
                    print(f"Likes: {post["stats"]["likes"]}")
                    print(f"Comments: {post["stats"]["comments"]}")
                    print(f"Published: {post["published"]}")
                    print()
        elif user_selection == "3":
            print("Goodbye")
            print()
            break
        else:
            print("Please enter valid option.")
            print()
