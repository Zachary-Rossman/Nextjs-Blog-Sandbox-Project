from schemas import (
    BlogStats,
    Post,
)

def calculate_interactions(post: Post) -> int:
    # Calculate total interactions in a post
    return post["stats"]["likes"] + post["stats"]["comments"]

def get_published_posts(
        posts: list[Post]
) -> list[Post]:
    # Retrieve published posts
    return [post for post in posts if post["published"]]
            

def calculate_blog_stats(
        posts: list[Post]
) -> BlogStats:
    total_posts = len(posts)
    published_posts = len(get_published_posts(posts))
    unpublished_posts = total_posts - published_posts
    total_likes = 0
    total_comments = 0
    total_interactions = 0

    for post in posts:
        total_likes += post["stats"]["likes"]
        total_comments += post["stats"]["comments"]
        total_interactions += calculate_interactions(post)

    return {
        "total_posts": total_posts,
        "published_posts": published_posts,
        "unpublished_posts": unpublished_posts,
        "total_likes": total_likes,
        "total_comments": total_comments,
        "total_interactions": total_interactions,
    }
