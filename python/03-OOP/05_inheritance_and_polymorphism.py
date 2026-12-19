class Post:
    def __init__(self, title: str, author: str):
        self.title = title
        self.author = author
        self.published = False

    def publish(self) -> None:
        self.published = True

    def preview(self) -> str:
        return f"{self.title} by {self.author}"
    
class TextPost(Post):
    def __init__(self, title: str, author: str, body: str):
        super().__init__(title, author)

        self.body = body

    def preview(self) -> str:
        return f"{self.title} - {self.body}"

class LinkPost(Post):
    def __init__(self, title: str, author: str, url: str):
        super().__init__(title, author)

        self.url = url

    def preview(self) -> str:
        return f"{self.title} - {self.url}"

if __name__ == "__main__":
    post1 = TextPost(
        "Learning Python", 
        "developer123",
        "Understanding inheritance."
    )

    post2 = LinkPost(
        "Python Documentation",
        "developer456",
        "https://docs.python.org"
    )

    print(vars(post1))
    print()

    post1.publish()

    print(post1.title)
    print(post1.author)
    print(post1.published)
    print(post1.preview())
    print()

    print(vars(post2))
    print()

    print(post2.title)
    print(post2.author)
    print(post2.published)
    print(post2.preview())
    print()

    posts: list[Post] = [post1, post2]

    for post in posts:
        print(post.preview())

    print()

    # I expect post1 to be a Post and TextPost since TextPost is a Post, not a LinkPost because post1 is not a LinkPost
    print(isinstance(post1, Post))
    print(isinstance(post1, TextPost))
    print(isinstance(post1, LinkPost))
