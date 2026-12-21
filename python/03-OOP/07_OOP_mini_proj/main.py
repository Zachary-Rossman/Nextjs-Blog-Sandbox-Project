from models import Author, TextPost, LinkPost
from blog import Blog

if __name__ == "__main__":
    blog = Blog()

    author = Author("Developer123", "Zach Rossman")

    blog.add_author(author)

    post1 = TextPost(
        blog.generate_post_id(),
        "Learning Python",
        author,
        "Understanding object-oriented programming."
    )

    blog.add_post(post1)

    post2 = LinkPost(
        blog.generate_post_id(),
        "Python Documentation",
        author,
        "https://docs.python.org"
    )

    blog.add_post(post2)

    post1.publish()

    print("=== All Posts ===")
    print()

    for post in blog.get_all_posts():
        print(post.post_id)
        print(post.preview())
        print()

    print("=== Published Posts ===")
    print()

    for post in blog.get_published_posts():
        print(post.preview())

    print()

    print("=== Individual Post ===")
    print()

    print(blog.get_post_by_id(2))
    print()

    for post in blog.get_all_posts():
        print(post.preview())


    post1.stats.add_like()
    post1.stats.add_like()
    post1.stats.add_comment()

    post2.stats.add_like()
    post2.stats.add_comment()
    post2.stats.add_comment()

    print("=== Blog Summary ===")
    print()

    print(blog)
    print(len(blog))
    print()

    statistics = blog.calculate_statistics()

    print("=== Blog Statistics ===")
    print()

    for key, value in statistics.items():
        print(f"{key}: {value}")

    print()

    print("=== Post Deletion ===")
    print()
    
    print(blog.delete_post(2))
    print(blog.delete_post(2))
    
    print()
    
    print("=== Remaining Posts ===")
    print()

    print("=== Statistics After Deletion ===")
    print()

    statistics = blog.calculate_statistics()

    for key, value in statistics.items():
        print(f"{key}: {value}")

    print()
    