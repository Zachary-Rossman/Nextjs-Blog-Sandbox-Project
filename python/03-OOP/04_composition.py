class Author:
    def __init__(self, username: str, display_name: str):
        self.username = username.strip().lower()
        self.display_name = display_name.strip()

class PostStats:
    def __init__(self):
        self._likes = 0
        self._comments = 0

    def add_like(self) -> None:
        self._likes += 1

    def add_comment(self) -> None:
        self._comments += 1

    def calculate_interactions(self) -> int:
        return self._likes + self._comments

    @property
    def likes(self) -> int:
        return self._likes

    @property
    def comments(self) -> int:
        return self._comments
    
class Post:
    def __init__(self, title: str, body: str, author: Author):
        self.title = title
        self.body = body
        self.author = author
        self.stats = PostStats()
        self.published = False

if __name__ == "__main__":
    author1 = Author("Developer123", "Zach Rossman")

    print(author1.username)
    print(author1.display_name)
    print()

    post1 = Post(
        "Learning Composition",
        "Understanding relationships between object.",
        author1
    )

    print(post1.title)
    print(post1.author.username)
    print(post1.author.display_name)
    print()

    post2 = Post(
        "Learning PostgreSQL",
        "Exploring realtional databases.",
        author1
    )

    author1.display_name = "Zachary Rossman"

    print(post1.author.display_name)
    print(post2.author.display_name)
    print()

    post1.stats.add_like()
    post1.stats.add_like()
    post1.stats.add_comment()

    post2.stats.add_like()

    print("=== Post 1 ===")
    print()

    print(f"Title: {post1.title}")
    print(f"Author: {post1.author.display_name}")
    print(f"Username: {post1.author.username}")
    print(f"Likes: {post1.stats.likes}")
    print(f"Comments: {post1.stats.comments}")
    print(f"Total Interactions: {post1.stats.calculate_interactions()}")
    print()

    print("=== Post 2 ===")
    print()
    
    print(f"Title: {post2.title}")
    print(f"Author: {post2.author.display_name}")
    print(f"Username: {post2.author.username}")
    print(f"Likes: {post2.stats.likes}")
    print(f"Comments: {post2.stats.comments}")
    print(f"Total Interactions: {post2.stats.calculate_interactions()}")
    print()

    print(post1.author is post2.author)
    print(post1.stats is post2.stats)
    print()
    