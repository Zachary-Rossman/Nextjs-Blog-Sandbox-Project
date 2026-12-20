from models import Author, Post

if __name__ == "__main__":
    author = Author("Developer123", "Zach Rossman")

    post1 = Post(1, "Learning Python", author)
    post2 = Post(2, "Learning PostgreSQL", author)

    post1.publish()

    post1.stats.add_like()
    post1.stats.add_like()
    post1.stats.add_comment()

    print("=== Post Details ===")
    print()

    print(post1)
    print(repr(post1))
    print(post1.preview())
    print(post1.published)
    print(post1.stats)
    print(post1.stats.calculate_interactions())
    print()

    print("=== Object Comparisons ===")
    print()

    print(post1.author is author)
    print(post2.author is author)
    print(isinstance(post1.author, Author))
    print()

    author.display_name = "Zachary Rossman"

    print(post1.author.display_name)
    print(post2.author.display_name)
