class Post:
    platform = "DevConnect"

    def __init__(self, title: str, body: str, author: str):
        self.title = title
        self.body = body
        self.author = author
        self.likes = 0
        self.comments = 0
        self.published = False

    @classmethod
    def from_dict(cls, data: dict[str, str]) -> "Post":
        title = data["title"]
        body = data["body"]
        author = data["author"]

        new_post = cls(title, body, author)

        return new_post
    
    @staticmethod
    def validate_title(title: str) -> bool:
        return len(title.strip()) >= 5
    
    def publish(self) -> None:
        # Change object's published status to True
        self.published = True
    
    def add_like(self) -> None:
        # Increase the object's likes by one
        self.likes += 1
    
    def calculate_interactions(self) -> int:
        # Return combined likes and comments
        return self.likes + self.comments
    
if __name__ == "__main__":
    # - Create one post using the regular constructor.
    post1 = Post("Learning Python", "My first post.", "developer123")

    # - Create another post using from_dict().
    post_data = {
        "title": "Learning PostgreSQL", 
        "body": "Understanding relational database.",
        "author": "developer456",
    }

    post2 = Post.from_dict(post_data)

    # - Publish and add a like to the first post.
    post1.publish()
    post1.add_like()

    # Output
    print("=== Class Attributes and Methods ===")

    print(f"Post 1 Platform: {post1.platform}")
    print(f"Post 2 Platform: {post2.platform}")
    print()
    
    print(f"Post 1 Published: {post1.published}")
    print(f"Post 1 Likes: {post1.likes}")
    print()

    print(f"Post 2 Published: {post2.published}")
    print(f"Post 2 Likes: {post2.likes}")
    print()

    print(f"Valid Title: {Post.validate_title("Validtitle")}")
    print(f"Invalid Title: {Post.validate_title("A")}")
    print()

    print("=== Updated Platform ===")
    print()

    Post.platform = "DevConnect Blog"
    print(f"Post 1 Platform: {post1.platform}")
    print(f"Post 2 Platform: {post2.platform}")
