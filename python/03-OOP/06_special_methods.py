# SPECIAL METHODS ARE ALSO COMMONLY REFERRED TO AS DUNDER METHODS
class Post:
    def __init__(self, post_id: int, title: str, author: str):
        self.id = post_id
        self.title = title
        self.author = author

    def __str__(self) -> str:
        return f"{self.title} by {self.author}"

    def __repr__(self) -> str:
        return f"Post(post_id={self.id}, title={self.title!r}, author={self.author!r})"

    def __eq__(self, other: object) -> bool:
        if not isinstance(other, Post):
            return NotImplemented
        
        return self.id == other.id

class Blog:
    def __init__(self):
        self.posts: list[Post] = []

    def add_post(self, post: Post) -> None:
        # Appent the supplied post to the collection
        self.posts.append(post)

    def __len__(self) -> int:
        # Return number of posts in the collection
        return len(self.posts)

if __name__ == "__main__":
    post1 = Post(1, "Learning Python", "developer123")
    post2 = Post(2, "Learning SQL", "developer456")
    post3 = Post(1, "Learning Python", "developer123")

    print(post1)
    print(post2)
    print(post3)
    print()

    print(repr(post1))
    print(repr(post2))
    print(repr(post3))
    print()

    posts = [post1, post2, post3]

    print(posts)
    print()

    # print(post1 == post3)
    # print(post1 is post3)

    print(post1 == post2)
    print(post1 == post3)
    print(post1 is post3)
    print()

    blog = Blog()

    print(len(blog))
    print()

    blog.add_post(post1)
    blog.add_post(post2)

    print(len(blog))
    print()

    print("=== String Representation ===")
    print()
    