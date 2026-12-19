class Post:
    platform = "DevConnect"

    def __init__(self, title: str, body: str, author: str):
        self.title = title
        self.body = body
        self.author = author
        self._likes = 0
        self.comments = 0
        self.published = False

    @classmethod
    def from_dict(cls, data: dict[str, str]) -> "Post":
        title = data["title"]
        body = data["body"]
        author = data["author"]

        new_post = cls(title, body, author)

        return new_post

    @property
    def title(self) -> str:
        return self._title

    @property
    def likes(self) -> int:
        return self._likes

    @title.setter
    def title(self, value: str) -> None:
        # Clean supplied value
        value = value.strip()

        # Validate cleaned title
        validation = self.validate_title(value)

        # Raise ValueError if invalid
        if not validation:
            raise ValueError("Title must be at least 5 characters long.")
        
        # Assign the valid title to self._title
        self._title = value
    
    @staticmethod
    def validate_title(title: str) -> bool:
        return len(title.strip()) >= 5
    
    def publish(self) -> None:
        # Change object's published status to True
        self.published = True
    
    def add_like(self) -> None:
        # Increase the object's likes by one
        self._likes += 1
    
    def calculate_interactions(self) -> int:
        # Return combined likes and comments
        return self.likes + self.comments
    
if __name__ == "__main__":
    post = Post(
        "  Learning Python  ",
        "Understanding encapsulation",
        "developer123"
    )

    print(post.title)
    print()

    post.title = "Learning Encapsulation"

    print(post.title)
    print()

    try:
        post.title = "Hi"
    except ValueError as error:
        print(error)
        print()

    print(post.title)
    print()

    post.add_like()
    post.add_like()

    print(post.likes)
    print()

    print(vars(post))
    print()

    try:
        post.likes = -500
    except AttributeError as error:
        print(error)
        print()

    print(post.likes)
    print()

    try:
        invalid_post = Post("Hi", "Test body", "developer123")
    except ValueError as error:
        print(error)
        print()
    