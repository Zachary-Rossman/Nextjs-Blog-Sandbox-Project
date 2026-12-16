from typing import TypedDict

class PostStats(TypedDict):
    likes: int
    comments: int

class Post(TypedDict):
    id: int
    title: str
    body: str
    author: str
    stats: PostStats
    published: bool
    created_at: str
    updated_at: str

class BlogStats(TypedDict):
    total_posts: int
    published_posts: int
    unpublished_posts: int
    total_likes: int
    total_comments: int
    total_interactions: int
