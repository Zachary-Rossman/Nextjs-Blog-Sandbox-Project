from datetime import datetime, timezone
from schemas import Post
from validation import (
    validate_title,
    validate_body,
    validate_author,
    normalize_author,
)

def generate_post_id(posts: list[Post]) -> int:
    # Generate next ID
    if not posts:
        return 1

    return max(post["id"] for post in posts) + 1

def create_post(
        post_id: int,
        title: str,
        body: str,
        author: str
) -> Post | None:
    # Clean and normalize inputs
    title = title.strip()
    body = body.strip()
    author = normalize_author(author)

    # Validate inputs
    if not validate_title(title):
        return None

    if not validate_body(body):
        return None

    if not validate_author(author):
        return None

    # Generate timestamps
    timestamp = datetime.now(timezone.utc).isoformat()

    # Construct post dictionary
    post: Post = {
        "id": post_id,
        "title": title,
        "body": body,
        "author": author,
        "stats": {
            "likes": 0,
            "comments": 0,
        },
        "published": False,
        "created_at": timestamp,
        "updated_at": timestamp,
    }

    return post

def get_all_posts(posts: list[Post]) -> list[Post]:
    return posts

def get_post_by_id(
        posts: list[Post],
        post_id: int
) -> Post | None:
    # Retrieve post by ID
    for post in posts:
        if post["id"] == post_id:
            return post

    return None

def update_post(
        posts: list[Post],
        post_id: int,
        title: str,
        body: str
) -> Post | None:
    # Retrieve existing post
    post = get_post_by_id(posts, post_id)

    if post is None:
        return None
    
    # Clean inputs
    title = title.strip()
    body = body.strip()

    # Validate inputs
    if not validate_title(title):
        return None

    if not validate_body(body):
        return None

    # Generate timestamp
    timestamp = datetime.now(timezone.utc).isoformat()

    # Update Post Dictionary
    post.update({
        "title": title,
        "body": body,
        "updated_at": timestamp,
    })
        
    return post

def delete_post(
        posts: list[Post],
        post_id: int
) -> bool:
    # Delete Post
    deleted_post = get_post_by_id(posts, post_id)

    if deleted_post is None:
        return False

    posts.remove(deleted_post)

    return True

def toggle_published(
        posts: list[Post],
        post_id: int
) -> Post | None:
    # Change published status
    post = get_post_by_id(posts, post_id)

    if post is None:
        return None

    # Generate timestamp
    timestamp = datetime.now(timezone.utc).isoformat()

    post.update({
        "published": not post["published"],
        "updated_at": timestamp,
    })

    return post
