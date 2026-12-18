import json
from pathlib import Path
from posts import (
    create_post, 
    delete_post,
    generate_post_id,
    get_all_posts,
    get_post_by_id,
    toggle_published,
    update_post,
)
from schemas import Post
from stats import calculate_blog_stats
from storage import (
    load_posts,
    save_posts,
)

FILE_PATH = Path(__file__).resolve().parent / "posts.json"

if __name__ == "__main__":
    print("=== Persistent Blog Management System ===")
    print("Version 2.0.0")
    print()

    try:
        posts: list[Post] = load_posts(FILE_PATH)
    except json.JSONDecodeError:
        print("The JSON file contains invalid data.")
        raise SystemExit(1)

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
            print("=== Create Post ===")
            print()

            title = input("Input a title: ").strip()
            body = input("Input a body: ").strip()
            author = input("Input your username: ").strip().lower()
            print()

            post_id = generate_post_id(posts)
            new_post = create_post(post_id, title, body, author)

            if new_post is None:
                print("Post creation failed. Please check your inputs.")
                print()
                continue
            else:
                posts.append(new_post)

                # Use created post to save to json
                save_posts(FILE_PATH, posts)

                print("Post successfully created!")
                print()
                
                new_post = posts[-1]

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
            print("=== All Posts ===")
            print()

            all_posts = get_all_posts(posts)

            if not all_posts:
                print("No posts to display.")
                print()
            else:
                for post in all_posts:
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
                print("=== See Individual Post ===")
                print()
                post_id = int(input("Input Post ID you would like to retrieve: "))
                print()
            except ValueError:
                print("Please enter a valid numerical post ID.")
                print()
                continue
            else:
                post = get_post_by_id(posts, post_id)

                if post is None:
                    print("Post does not exist.")
                    print()
                    continue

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
            try:
                print("=== Edit Post ===")
                print()

                post_id = int(input("Input Post ID you would like to edit: "))
                print()
            except ValueError:
                print("Please enter a valid numerical post ID")
                print()
                continue
            else:
                initial_post = get_post_by_id(posts, post_id)

                if initial_post is None:
                    print("Post does not exist.")
                    print()
                    continue
                
                initial_title = initial_post["title"]
                initial_body = initial_post["body"]

                confirm_title = input("Confirm if you would like to edit this post's title (y/n): ").strip().lower()
                confirm_body = input("Confirm if you would like to edit this post's body (y/n): ").strip().lower()
                print()

                if confirm_title == "n":
                    new_title = initial_title
                elif confirm_title == "y":
                    new_title = input("Input new title to this post: ")
                    print()
                elif confirm_title == "":
                    print("Title is required.")
                    print()
                    continue
                else:
                    print("Please input valid title")
                    print()
                    continue

                if confirm_body == "n":
                    new_body = initial_body
                elif confirm_body == "y":
                    new_body = input("Input new body to this post: ").strip()
                    print()
                elif confirm_body == "":
                    print("Body is required.")
                    print()
                    continue
                else:
                    print("Please input a value post body.")
                    print()
                    continue

                updated_post = update_post(posts, post_id, new_title, new_body)

                if updated_post is None:
                    print("Post update failed. Please check your inputs.")
                    print()
                    continue
                else:
                    save_posts(FILE_PATH, posts)

                    print("=== Updated Post ===")
                    print()

                    print(f"ID: {updated_post["id"]}")
                    print(f"Title: {updated_post["title"]}")
                    print(f"Body: {updated_post["body"]}")
                    print(f"Author: {updated_post["author"]}")
                    print(f"Likes: {updated_post["stats"]["likes"]}")
                    print(f"Comments: {updated_post["stats"]["comments"]}")
                    print(f"Published: {updated_post["published"]}")
                    print()
        
        elif user_selection == "5":
            try:
                print("=== Delete Post ===")
                print()

                post_id = int(input("Input Post ID you would like to delete: "))
                print()
                confirmation = input("Confirm to delete post (y/n): ").strip().lower()
                print()
            except ValueError:
                print("Please enter a valid numerical post ID")
                print()
                continue
            else:
                if confirmation == "n":
                    print("Post not deleted.")
                    print()
                    continue
                elif confirmation == "y":
                    deleted = delete_post(posts, post_id)

                    if deleted:
                        save_posts(FILE_PATH, posts)
                        print("Post deleted successfully")
                        print()
                    else:
                        print("Post does not exist.")
                        print()
                else:
                    print("Please enter valid input into confirmation.")
                    print()
                    continue
        
        elif user_selection == "6":
            try:
                print("=== Publish Or Unpublish Post ===")
                print()

                post_id = int(input("Input Post ID you would like to publish or unpublish: "))
            except ValueError:
                print("Please enter a valid numerical post ID")
                print()
                continue
            else:
                published_post = toggle_published(posts, post_id)

                if published_post is None:
                    print("Post does not exist.")
                    print()
                    continue
                else:
                    save_posts(FILE_PATH, posts)
                    
                    print("=== Updated Post ===")
                    print()

                    print(f"ID: {published_post["id"]}")
                    print(f"Title: {published_post["title"]}")
                    print(f"Body: {published_post["body"]}")
                    print(f"Author: {published_post["author"]}")
                    print(f"Likes: {published_post["stats"]["likes"]}")
                    print(f"Comments: {published_post["stats"]["comments"]}")
                    print(f"Published: {published_post["published"]}")
                    print()
        
        elif user_selection == "7":
            blog_stats = calculate_blog_stats(posts)

            print("=== Blog Statistics ===")
            print()

            print(f"Total Posts: {blog_stats["total_posts"]}")
            print(f"Published Posts: {blog_stats["published_posts"]}")
            print(f"Unpublished Posts: {blog_stats["unpublished_posts"]}")
            print(f"Total Likes: {blog_stats["total_likes"]}")
            print(f"Total Comments: {blog_stats["total_comments"]}")
            print(f"Total Interactions: {blog_stats["total_interactions"]}")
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
