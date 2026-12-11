import requests

API_URL = "https://jsonplaceholder.typicode.com/posts"

def get_post(post_id):
    response = requests.get(
        f"{API_URL}/{post_id}",
        timeout=10
    )

    response.raise_for_status()

    return response.json()

if __name__ == "__main__":
    # Display the application heading.
    print("=== External Blog Post Retrieval ===")
    print()

    try:
        # Ask the user to enter a post ID.
        post_input = int(input("Enter Post ID: "))
        print()
        
        # Call get_post() and capture its returned dictionary.
        post = get_post(post_input)
    except requests.exceptions.RequestException as error:
        # Handle requests.exceptions.RequestException for failed HTTP requests.
        print(f"Unable to retrieve post: {error}")
    except ValueError:
        # Handle ValueError for invalid numerical input.
        print("Please enter a valid numerical post ID.")
    else:
        # Display the retrieved post information when successful.
        print(f"Post ID: {post["id"]}")
        print(f"User ID: {post["userId"]}")
        print(f"Title: {post["title"]}")
        print(f"Body: {post["body"]}")
        