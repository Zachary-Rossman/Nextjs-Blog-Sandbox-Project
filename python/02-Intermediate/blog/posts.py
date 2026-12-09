from blog.validation import (
    normalize_author,
    validate_title,
)

def create_post(title, author):
    # Call Validation Functions
    normalized_author = normalize_author(author)

    validated_title = validate_title(title)

    if not validated_title:
        print("Error creating post.")
        return None
    else:
        new_post = ({
            "title": title,
            "author": normalized_author,
            "stats": {
                "likes": 0,
                "comments": 0
            }
        })
        
        return new_post
        