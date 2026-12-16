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
    # Edit posts
    print()

def delete_post(
        posts: list[Post],
        post_id: int
) -> bool:
    # Delete Post
    print()

def toggle_published(
        posts: list[Post],
        post_id: int
) -> Post | None:
    # Change published status
    print()
