from models import Author, TextPost, LinkPost
from blog import Blog

def display_menu() -> None:
    # Display application menu
    print("=====================================")
    print("    OOP BLOG MANAGEMENT SYSTEM    ")
    print("          Version 3.0.0          ")
    print("=====================================")
    print()
    
    print("1. Register an author")
    print("2. View all authors")
    print("3. Create a text post")
    print("4. Create a link post")
    print("5. View all posts")
    print("6. View an individual post")
    print("7. View published posts")
    print("8. Edit a post")
    print("9. Delete a post")
    print("10. Publish or unpublish a post")
    print("11. Add a like")
    print("12. Add a comment")
    print("13. View blog statistics")
    print("14. Exit")
    print()

def _prompt_post_id() -> int | None:
    # Helper to safely collect an integer post id
    raw_id = input("Enter post ID: ").strip()

    try:
        return int(raw_id)
    except ValueError:
        print("Invalid post ID. Please enter a number.")
        return None

def register_author(blog: Blog) -> None:
    # Display heading
    print("=== Register Author ===")
    print()

    # Gather username and display name to create a user
    username = input("Enter username (min 5 characters): ")
    display_name = input("Enter display name: ")

    try:
        author = Author(username, display_name)

        blog.add_author(author)

        print(f"Author '{author}' registered successfully.")
        print()
    except ValueError as error:
        print(f"Error: {error}")
        print()

def view_authors(blog: Blog) -> None:
    # Display heading
    print("=== Registered Authors ===")
    print()

    # Retrieve all registered authors
    authors = blog.get_all_authors()

    # Check whether the collection is empty
    if not authors:
        print("No authors registered yet.")
        return

    # Loop through authors
    for author in authors:
        # Display each author
        print(f"- {author}")

    print()
    print(f"Total Authors: {len(authors)}")
    print()

def create_text_post(blog: Blog) -> None:
    # Display header
    print("=== Create A Text Post ===")
    print()

    # Gather username and get author
    username = input("Enter author username: ")
    author = blog.get_author_by_username(username)

    # Check whether author is empty
    if author is None:
        print("Author not found. Please register the author first.")
        return

    # Gather title and body inputs
    title = input("Enter post title (min 5 characters): ")
    body = input("Enter post body (min 10 characters): ")
    print()

    try:
        # Create post
        post_id = blog.generate_post_id()
        post = TextPost(post_id, title, author, body)

        blog.add_post(post)

        print(f"Text post created successfully with ID {post_id}.")
    except ValueError as error:
        print(f"Error: {error}")

def create_link_post(blog: Blog) -> None:
    # Display Header
    print("=== Create A Link Post === ")
    print()

    # Gather username and get author
    username = input("Enter author username: ")
    author = blog.get_author_by_username(username)

    # Check whether author is empty
    if author is None:
        print("Author not found. Please register the author first.")
        print()
        return

    # Gather post title and link for post
    title = input("Enter post title (min 5 characters): ")
    url = input("Enter URL (must start with http:// or https://): ")

    try:
        # Create Post
        post_id = blog.generate_post_id()
        post = LinkPost(post_id, title, author, url)

        blog.add_post(post)

        print(f"Link post created successfully with ID {post_id}")
    except ValueError as error:
        print(f"Error: {error}")
        print()

def view_all_posts(blog: Blog) -> None:
    # Display header
    print("=== All Posts ===")
    print()

    # Get all posts
    posts = blog.get_all_posts()

    # Check for empty posts collection
    if not posts:
        print("No posts available.")
        print()
        return

    # Loop through posts and display post data
    for post in posts:
        status = "Published" if post.published else "Draft"
        print(f"[ID: {post.post_id}] ({status}) {post} | {post.stats}")
        print()

def view_individual_post(blog: Blog) -> None:
    # Display header
    print("=== View Individual Post ===")
    print()

    # Get post
    post_id = _prompt_post_id()

    # Validate ID exists
    if post_id is None:
        return

    # Get post
    post = blog.get_post_by_id(post_id)

    # Check if post is empty
    if post is None:
        print(f"Post with ID {post_id} not found.")
        print()
        return

    # Set status based on whether post is published or not
    status = "Published" if post.published else "Draft"

    # Display post
    print(f"ID: {post.post_id}")
    print(f"Title: {post.title}")
    print(f"Author: {post.author}")
    print(f"Status: {status}")
    print(f"Stats: {post.stats}")
    if isinstance(post, TextPost):
        print(f"Body: {post.body}")
    elif isinstance(post, LinkPost):
        print(f"URL: {post.url}")
    print()

def view_published_posts(blog: Blog) -> None:
    # Display header
    print("=== Published Posts ===")

    # Get published posts
    published_posts = blog.get_published_posts()

    # Check for empty published_posts
    if not published_posts:
        print("No published posts available.")
        print()
        return

    # Loop through published posts and display them
    for post in published_posts:
        print(f"[ID: {post.post_id}] {post.preview()} | {post.stats}")
        print()

def edit_post(blog: Blog) -> None:
    # Display Header
    print("=== Edit A Post ===")
    print()

    # Gather post to be edited
    post_id = _prompt_post_id()

    # Check for valid post ID
    if post_id is None:
        return

    # Get post
    post = blog.get_post_by_id(post_id)

    # Check for empty post
    if post is None:
        print(f"Post with ID {post_id} not found.")
        print()
        return

    # Edit post
    print("Leave a field blank to keep its current value.")
    print()

    # Set new and original title
    new_title = input(f"New title [{post.title}]: ").strip()
    original_title = post.title

    try:
        if new_title:
            post.title = new_title

        if isinstance(post, TextPost):
            new_body = input("New body: ").strip()

            if new_body:
                post.body = new_body
        elif isinstance(post, LinkPost):
            new_url = input(f"New URL [{post.url}]: ").strip()
            print()

            if new_url:
                post.url = new_url

        # Display success message
        print(f"Post ID {post_id} updated successfully.")
        print()
    except ValueError as error:
        # Make title the original title if unedited
        post.title = original_title

        print(f"Error: {error}")
        print()

def delete_post(blog: Blog) -> None:
    # Display header
    print("=== Delete A Post ===")
    print()

    # Gather post ID and confirm deletion of post
    post_id = _prompt_post_id()
    confirmation = input("Confirm deletion of this post (y/n): ").strip().lower()

    # Validate confirmation
    if confirmation == "n":
        print("Post will not be deleted.")
        print()
        return
    elif confirmation == "y":
        # Validate post ID
        if post_id is None:
            return
        
        # Delete post if post exists
        if blog.delete_post(post_id):
            print(f"Post ID {post_id} deleted successfully.")
            print()
        else:
            print(f"Post with ID {post_id} not found.")
            print()
    else:
        print("Please input valid input.")
        print()

def toggle_publish_post(blog: Blog) -> None:
    # Display header
    print("=== Publish Or Unpublish Post ===")
    print()

    # Gather post ID
    post_id = _prompt_post_id()

    # Validate post ID
    if post_id is None:
        return

    # Get post
    post = blog.get_post_by_id(post_id)

    # Validate post exists
    if post is None:
        print(f"Post with ID {post_id} not found.")
        print()
        return

    # Change published status
    if post.published:
        post.unpublish()
        print(f"Post ID {post_id} has been unpublished.")
        print()
    else:
        post.publish()
        print(f"Post ID {post_id} is now published.")
        print()

def add_like(blog: Blog) -> None:
    # Display header
    print("=== Add a Like ===")
    print()

    # Gather post ID
    post_id = _prompt_post_id()

    # Validate post ID
    if post_id is None:
        return

    # Get post
    post = blog.get_post_by_id(post_id)

    # Check if post exists
    if post is None:
        print(f"Post with ID {post_id} not found.")
        print()
        return

    # Add like
    post.stats.add_like()

    # Display like added confirmation
    print(f"Like added! Post ID {post_id} now has {post.stats}.")
    print()

def add_comment(blog: Blog) -> None:
    # Display header
    print("=== Add a Comment ===")
    print()

    # Gather post ID
    post_id = _prompt_post_id()

    # Validate post ID
    if post_id is None:
        return

    # Get post
    post = blog.get_post_by_id(post_id)

    # Validate post exists
    if post is None:
        print(f"Post with ID {post_id} not found.")
        print()
        return

    # Add comment
    post.stats.add_comment()

    # Display comment added confirmation
    print(f"Comment added! Post ID {post_id} now has {post.stats}.")

def view_statistics(blog: Blog) -> None:
    # Display header
    print("=== Blog Statistics ===")
    print()

    print(blog)
    print()

    # Get stats
    stats = blog.calculate_statistics()

    # Display stats
    print(f"Total Authors:      {stats['total_authors']}")
    print(f"Total Posts:        {stats['total_posts']}")
    print(f"Published Posts:    {stats['published_posts']}")
    print(f"Unpublished Posts:  {stats['unpublished_posts']}")
    print(f"Total Likes:        {stats['total_likes']}")
    print(f"Total Comments:     {stats['total_comments']}")
    print(f"Total Interactions: {stats['total_interactions']}")

def main() -> None:
    # Create blog instance
    blog = Blog()

    # Start an infinite application loop
    while True: 
        # Display menu
        display_menu()

        # Collect user input
        selection = input("Select an option: ").strip()
        print()

        # Evaluate user input, handle invalid selections, & call appropriate function
        if selection == "1":
            register_author(blog)
            print()

        elif selection == "2":
            view_authors(blog)
            print()   

        elif selection == "3":
            create_text_post(blog)
            print()

        elif selection == "4":
            create_link_post(blog)
            print()

        elif selection == "5":
            view_all_posts(blog)
            print()

        elif selection == "6":
            view_individual_post(blog)
            print()

        elif selection == "7":
            view_published_posts(blog)
            print()

        elif selection == "8":
            edit_post(blog)
            print()

        elif selection == "9":
            delete_post(blog)
            print()

        elif selection == "10":
            toggle_publish_post(blog)
            print()

        elif selection == "11":
            add_like(blog)
            print()

        elif selection == "12":
            add_comment(blog)
            print()

        elif selection == "13":
            view_statistics(blog)
            print()

        elif selection == "14":
            print("Goodbye.")
            print()
            break

        else:
            print("Please enter a valid selection.")
            print()
            continue

if __name__ == "__main__":

    main()
