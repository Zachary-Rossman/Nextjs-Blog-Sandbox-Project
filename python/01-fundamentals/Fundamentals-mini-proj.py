# Global Variables
posts = [
    {
        "id": 1,
        "title": "First Test Post",
        "body": "Test body, abcdefghijklmnopqrstuvxyz",
        "author": "DeVEloPeR123",
        "stats": {
            "likes": 25,
            "comments": 10,
        },
        "published": True,
    },
    {
            "id": 2,
            "title": "2nd Test Post",
            "body": "2nd Test body",
            "author": "DeVEloPeR123",
            "stats": {
                "likes": 50,
                "comments": 22,
            },
            "published": True,
        },
]

# Functions
def create_post(posts, next_post_id):
    print("=== Create Post ===")
    title = input("Input a title: ").strip()
    body = input("Input a body: ").strip()
    author = input("Input your username: ").strip().lower()
    publish_post = input("Published post? (y/n): ").strip().lower()
    print()

    if not (title and body and author and publish_post):
        print("Fields cannot be blank.")
        print()
        return next_post_id
    else:
        # Set likes and comments to zero
        likes = 0
        comments = 0

        # Define publish_post
        if publish_post == "y":
            publish_post = True
        elif publish_post == "n":
            publish_post = False
        else:
            print("Publish Post value must be valid")
            print()
            return next_post_id
        
        # Create the new post
        posts.append({
                    "id": next_post_id,
                    "title": title,
                    "body": body,
                    "author": author,
                    "stats": {
                        "likes": likes,
                        "comments": comments,
                    },
                    "published": publish_post,
                },)

        print("Successfully created new post!")
        print()
        
        next_post_id += 1
        return next_post_id
    
def get_post_by_id(posts, post_id):
    for post in posts:
        if str(post["id"]) == post_id:
            return post
        
    return None

def edit_post(post):
    # Define initial values
    initial_title = post["title"]
    initial_body = post["body"]
    initial_published_status = post["published"]

    print("=== Edit Post ===")
    print()
    view_single_post(post)

    # Update Title
    title_choice = input("Would you like to update this post's title? (y/n): ").strip().lower()
    if title_choice == "y":
        new_title = input("Input updated title: ").strip()
        # Validate new title
        if not new_title:
            print("Updated title cannot be blank")
            return
    elif title_choice == "n":
        print("This title will stay the same")
        new_title = initial_title
        print()
    else:
        print("Please input valid command")
        return

    # Update Body
    body_choice = input("Would you like to update this post's body? (y/n): ").strip().lower()
    if body_choice == "y":
        new_body = input("Input updated body: ").strip()
        # Validate new body
        if not new_body:
            print("Updated body cannot be blank")
            return
    elif body_choice == "n":
        print("This body will stay the same")
        new_body = initial_body
    else:
        print("Please input valid command")
        return

    # Update Published Status
    published_choice = input("Would you like to update this post's published status? (y/n): ").strip().lower()
    if published_choice == "y":
        new_publish_post = input("Input updated published status (y/n): ").strip().lower()
        # Define publish_post
        if not new_publish_post:
            print("Updated published status cannot be blank")
            return
        elif new_publish_post == "y":
            new_publish_post = True
        elif new_publish_post == "n":
            new_publish_post = False
        else:
            print("Please input valid published status")
            return
    elif published_choice == "n":
        print("This post's published status will stay the same")
        new_publish_post = initial_published_status
        print()
    else:
        print("Please input valid command")
        return

    # Update post, display success message and display updated post
    post.update({
        "title": new_title,
        "body": new_body,
        "published": new_publish_post
    })
    print("Post successfully updated")
    print()
    view_single_post(post)

def view_all_posts(posts):
    if not posts:
        print("No valid Posts")
        print()
    
    print("==== All Posts ===")
    for post in posts:
        print(f"ID: {post["id"]}")
        print(f"Title: {post["title"]}")
        print(f"Body: {post["body"]}")
        print(f"Author: {post["author"].lower()}")
        print(f"{post["stats"]["likes"]} likes")
        print(f"{post["stats"]["comments"]} comments")
        print(f"Published? - {post["published"]}")
        print()

def view_single_post(post):
    print(f"Title: {post["title"]}")
    print(f"Body: {post["body"]}")
    print(f"Author: {post["author"]}")
    print(f"{post["stats"]["likes"]} likes")
    print(f"{post["stats"]["comments"]} comments")
    print(f"Published? - {post["published"]}")
    print()

def init():
    print("BLOG MANAGEMENT SYSTEM")
    print()

    existing_ids = [post["id"] for post in posts]
    next_post_id = max(existing_ids, default=0) + 1

    while True:
        print("1. View all posts") # Completed
        print("2. View a single post") # Completed
        print("3. Create a post") # Completed
        print("4. Edit a post")
        print("5. Delete a post")
        print("6. View blog statistics")
        print("7. Exit") # Completed
        print()
        
        selection = input("Select an option: ")

        if selection == "1":
            view_all_posts(posts) 
        
        elif selection == "2":
            post_id = input("Enter Post ID: ")
            print()
            post = get_post_by_id(posts, post_id)
            if not post:
                print("Invalid post ID")
                print()
            else:
                view_single_post(post)
        
        elif selection == "3":
            print()
            next_post_id = create_post(posts, next_post_id)

        elif selection == "4":
            post_id = input("Enter Post ID: ")
            print()
            post = get_post_by_id(posts, post_id)
            if not post:
                print("Invalid post ID")
                print()
            else:
                edit_post(post)
        
        elif selection == "5":
            print("Delete a post")
        
        elif selection == "6":
            print("View blog statistics")
        
        elif selection == "7": 
            break
        
        else:
            print("Please select a valid option")

# Call Init
init()
