from posts import (
    create_post, 
    generate_post_id,
    get_all_posts,
    get_post_by_id,
)
from schemas import Post

if __name__ == "__main__":

    print("=== Persistent Blog Management System ===")
    print("Version 2.0.0")
    print()

    posts: list[Post] = []

    while True:
        print("1. Create Post")
        print("2. View all posts")
        print("3. View an individual post")
        print("4. Edit a post")
        print("5. Delete a post")
        print("6. Publish or unpublish a post")
        print("7. View blog statistics")
        print("8. Exit")
        print()

        user_selection = input("Select an option: ").strip()
        print()

        if user_selection == "1":
            title = input("Input a title: ").strip()
            body = input("Input a body: ").strip()
            author = input("Input your username: ").strip().lower()
            print()

            post_id = generate_post_id(posts)
            new_post = create_post(post_id, title, body, author)

            if new_post is None:
                print("Post creation failed. Please check your inputs.")
                print()
            else:
                posts.append(new_post)

                print("Post successfully created!")
                print()

                print("=== New Post ===")
                print()
                                    
                print(f"ID: {new_post["id"]}")
                print(f"Title: {new_post["title"]}")
                print(f"Body: {new_post["body"]}")
                print(f"Author: {new_post["author"]}")
                print(f"Likes: {new_post["stats"]["likes"]}")
                print(f"Comments: {new_post["stats"]["comments"]}")
                print(f"Published: {new_post["published"]}")
                print()

        elif user_selection == "2":
            all_posts = get_all_posts(posts)

            if not all_posts:
                print("No posts to display.")
                print()
            else:
                for post in all_posts:
                    print("=== Post Details ===")
                    print()
                    
                    print(f"ID: {post["id"]}")
                    print(f"Title: {post["title"]}")
                    print(f"Body: {post["body"]}")
                    print(f"Author: {post["author"]}")
                    print(f"Likes: {post["stats"]["likes"]}")
                    print(f"Comments: {post["stats"]["comments"]}")
                    print(f"Published: {post["published"]}")
                    print()
                            
        
        elif user_selection == "3":
            try:
                post_id = int(input("Input Post ID you would like to retrieve: "))
                print()
            except ValueError:
                print("Please enter a valid numerical post ID.")
                print()
                continue
            else:
                post = get_post_by_id(posts, post_id)

                print("=== Post Details ===")
                print()

                print(f"ID: {post["id"]}")
                print(f"Title: {post["title"]}")
                print(f"Body: {post["body"]}")
                print(f"Author: {post["author"]}")
                print(f"Likes: {post["stats"]["likes"]}")
                print(f"Comments: {post["stats"]["comments"]}")
                print(f"Published: {post["published"]}")
                print()
        
        elif user_selection == "4":
            print()
        
        elif user_selection == "5":
            print()
        
        elif user_selection == "6":
            print()
        
        elif user_selection == "7":
            print()
        
        elif user_selection == "8":
            print("Goodbye")
            print()
            break

        elif user_selection == "":
            error = TypeError("Please input a value")
            print(error)
            print()
        
        else:
            error = TypeError("Please input a valid selection.")
            print(error)
            print()
