class Post:
    def __init__(self, title: str, body: str, author: str):
        self.title = title
        self.body = body
        self.author = author
        self.likes = 0
        self.comments = 0
        self.published = False

    def publish(self) -> None:
        # Change object's published status to True
        self.published = not self.published

        return self

    def add_like(self) -> None:
        # Increase the object's likes by one
        self.likes += 1

    def calculate_interactions(self) -> int:
        # Return combined likes and comments
        return self.likes + self.comments

if __name__ == "__main__":
    # Create two separate post objects
    post1 = Post("Learning Python", "My first post.", "developer123")
    post2 = Post("Learning SQL", "My second post.", "developer456")

    # Publish the first post
    post1.publish()

    # Add two likes to the first post by calling add_like() twice
    post1.add_like()
    post1.add_like()

    print("=== Object-Oriented Blog POsts ===")
    print()

    print(f"Title: {post1.title}")
    print(f"Author: {post1.author}")
    print(f"Published: {post1.published}")
    print(f"Likes: {post1.likes}")
    print(f"Comments: {post1.comments}")
    print(f"Total Interactions: {post1.calculate_interactions()}")
    print()

    print(f"Title: {post2.title}")
    print(f"Author: {post2.author}")
    print(f"Published: {post2.published}")
    print(f"Likes: {post2.likes}")
    print(f"Comments: {post2.comments}")
    print(f"Total Interactions: {post1.calculate_interactions()}")
