from models import Author, Post

class Blog:
    def __init__(self):
       # Initialize an empty collection of authors
       self._authors: list[Author] = []
       
       # Initialize an empty collection of posts
       self._posts: list[Post] = []
       
    def get_author_by_username(
            self,
            username: str
    ) -> Author | None:
        # Normalize supplied username
        normalized_username = username.strip().lower()

        # Loop thorugh existing authors
        for author in self._authors:
            if author.username == normalized_username:
                return author

        return None

    def add_author(self, author: Author) -> None:
        # Check whether the username already exists
        if self.get_author_by_username(author.username) is not None:
            raise ValueError(f"Author '{author.username}' already exists.")

        self._authors.append(author)

    def get_all_authors(self) -> list[Author]:
        # Return a copy of the authors collection
        return self._authors.copy()

    def generate_post_id(self) -> int:
        # Return 1 if there are no existing posts
        if not self._posts:
            return 1

        return max(post.post_id for post in self._posts) + 1

    def get_post_by_id(
        self,
        post_id: int
    ) -> Post | None:
        # Loop through existing posts
        for post in self._posts:
            # Compare post IDs
            if post.post_id == post_id:
                # Return matching post
                return post
            
        # Return None if no match exists
        return None

    def add_post(self, post: Post) -> None:
        # Verify the supplied author is registered
        registered_author = self.get_author_by_username(
            post.author.username
        )

        if registered_author is not post.author:
            raise ValueError("Post author must be registed with this blog.")
        
        # Check for duplicate post IDs
        if self.get_post_by_id(post.post_id) is not None:
            raise ValueError(f"Post ID {post.post_id} already exists.")
        
        # Append the post to the collection
        self._posts.append(post)

    def get_all_posts(self) -> list[Post]:
        # Return a shallow copy of the posts collection
        return self._posts.copy()

    def delete_post(self, post_id: int) -> bool:
        # Retrieve existing post
        existing_post = self.get_post_by_id(post_id)

        # Return False if the post does not exist
        if existing_post is None:
            return False
        
        # Remove the post from the collection
        self._posts.remove(existing_post)

        # Return True
        return True

    def get_published_posts(self) -> list[Post]:
        # Return only posts whose published status is True
        return [post for post in self._posts if post.published]

    def __len__(self) -> int:
        # Return the number of posts in the blog
        return len(self._posts)

    def __str__(self) -> str:
        total_authors = len(self._authors)
        total_posts = len(self)

        author_label = "author" if total_authors == 1 else "authors"
        post_label = "post" if total_posts == 1 else "posts"

        return f"Blog containing {total_authors} {author_label} and {total_posts} {post_label}."

    def calculate_statistics(self) -> dict[str, int]:
        # Calculate total authors
        total_authors = len(self._authors)

        # Calculate total posts
        total_posts = len(self)

        # Initialize likes and comments
        total_likes = 0
        total_comments = 0

        # Calculate published and unpublished posts
        published_posts = 0
        unpublished_posts = 0

        # Loop through posts and accumulate statistics
        for post in self._posts:
            total_likes += post.stats.likes
            total_comments += post.stats.comments

            if post.published:
                published_posts += 1
            else:
                unpublished_posts += 1

        # Calculate total interactions
        total_interactions = total_likes + total_comments

        # Return statistics dictionary
        statistics = {
            "total_authors": total_authors,
            "total_posts": total_posts,
            "published_posts": published_posts,
            "unpublished_posts": unpublished_posts,
            "total_likes": total_likes,
            "total_comments": total_comments,
            "total_interactions": total_interactions,
        }

        return statistics
