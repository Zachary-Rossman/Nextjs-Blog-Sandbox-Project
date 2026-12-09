from blog.validation import (
    normalize_author,
    validate_title,
)


def create_post(title, author):
    normalized_author = normalize_author(author)
    validated_title = validate_title(title)

    if not validated_title or not normalized_author:
        return None

    new_post = {
        "title": title.strip(),
        "author": normalized_author,
        "stats": {
            "likes": 0,
            "comments": 0,
        },
        "published": False,
    }

    return new_post