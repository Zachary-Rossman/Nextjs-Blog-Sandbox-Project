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
        comment_label = "comment" if self.comments == 1 else "comments"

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

class TextPost(Post):
    def __init__(
            self,
            post_id: int,
            title: str,
            author: Author,
            body: str
    ):
        # Initialize inherited attributes
        super().__init__(post_id, title, author)
        
        # Assign body
        self.body = body

    @property
    def body(self) -> str:
        # Return non public body
        return self._body
    
    @body.setter
    def body(self, value: str) -> None:
        # Clean supplied body
        value = value.strip()
    
        # Validate cleaned body
        validation = self.validate_body(value)
    
        # Raise ValueError if invalid
        if not validation:
            raise ValueError("Body must be at least 10 characters long.")
            
        # Assign validated body to self._body
        self._body = value

    @staticmethod
    def validate_body(body: str) -> bool:
        return len(body.strip()) >= 10

    def preview(self) -> str:
        # Return the post title and body
        return f"{self.title} - {self.body}"

class LinkPost(Post):
    def __init__(
            self,
            post_id: int,
            title: str,
            author: Author,
            url: str
    ):
        # Initialize inherited attributes
        super().__init__(post_id, title, author)

        # Assign URL
        self.url = url

    @property
    def url(self) -> str:
        # Return non public url
        return self._url

    @url.setter
    def url(self, value: str) -> None:
        # Clean supplied url
        value = value.strip()

        # Validate cleaned url
        validation = self.validate_url(value)

        # Raise error if validation fails
        if not validation:
            raise ValueError("URL must start with 'http://' or 'https://'.")

        # Assign validated url to self._url
        self._url = value

    @staticmethod
    def validate_url(url: str) -> bool:
        cleaned = url.strip()
        prefixes = ("https://", "http://")

        for prefix in prefixes:
            # Check whether the URL starts with this prefix
            if cleaned.startswith(prefix) and len(cleaned) > len(prefix):
                return True

        return False
            
    def preview(self) -> str:
        # Return title and url
        return f"{self.title} - {self.url}"
