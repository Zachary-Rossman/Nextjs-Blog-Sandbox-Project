class Author:
    def __init__(self, username: str, display_name: str):
        # Clean names
        display_name = display_name.strip()
        username = username.strip().lower()

        # Validate Username
        if not Author.validate_username(username):
            raise ValueError("Username must be at least 5 characters long.")

        if not display_name:
            raise ValueError("Display name cannot be blank.")
        
        # Assign attributes
        self.username = username
        self.display_name = display_name
    
    @staticmethod
    def validate_username(username: str) -> bool:
        # Validate supplied username
        return len(username.strip()) >= 5

    def __str__(self) -> str:
        # Return a readable representation
        return f"{self.display_name} (@{self.username})"

class PostStats:
    def __init__(self):
        # Initialize non-public attributes
        self._likes = 0
        self._comments = 0

    @property
    def likes(self) -> int:
        # Return likes
        return self._likes

    @property
    def comments(self) -> int:
        # Return comments
        return self._comments

    def add_like(self) -> None:
        # Increment likes
        self._likes += 1

    def add_comment(self) -> None:
        # Increment comments
        self._comments += 1

    def calculate_interactions(self) -> int:
        # Return combined interactions
        return self._likes + self._comments

    def __str__(self) -> str:
        like_label = "like" if self.likes == 1 else "likes"
        comment_label = "comment" if self.comments ==1 else "comments"

        return f"{self.likes} {like_label}, {self.comments} {comment_label}"

class Post:
    platform = "DevConnect"

    def __init__(
            self,
            post_id: int,
            title: str,
            author: Author
    ):
        # Assign values
        self.post_id = post_id
        self.title = title
        self.author = author
        self.stats = PostStats()
        self._published = False

    @property
    def title(self) -> str:
        # Return non public title
        return self._title

    @title.setter
    def title(self, value: str) -> None:
        # Clean supplied title
        value = value.strip()

        # Validate cleaned title
        validation = self.validate_title(value)

        # Raise ValueError if invalid
        if not validation:
            raise ValueError("Title must be at least 5 characters long.")
        
        # Assign validated title to self._title
        self._title = value

    @staticmethod
    def validate_title(title: str) -> bool:
        # Require at least five characters
        return len(title.strip()) >= 5

    @property
    def published(self) -> bool:
        # Retrieve non public published status
        return self._published
    
    def publish(self) -> None:
        # Set published status to true
        self._published = True

    def unpublish(self) -> None:
        # Set published status to False
        self._published = False

    def __str__(self) -> str:
        # Return human-readable post information
        return f"{self.title} by {self.author.display_name} (@{self.author.username})"

    def __repr__(self) -> str:
        # Return developer friendly representation
        return f"Post(post_id={self.post_id}, title={self.title!r}, author={self.author.username!r})"

    def __eq__(self, other: object) -> bool:
        # Check whether other is a post
        if not isinstance(other, Post):
            return NotImplemented
        
        # Compare post IDs
        return self.post_id == other.post_id

    def preview(self) -> str:
        # Return title and author's username
        return f"{self.title} by {self.author.username}"
