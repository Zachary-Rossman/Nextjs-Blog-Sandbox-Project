# Imports
import math

from blog_utils import (
    calculate_interactions,
    normalize_author,
    validate_title,
)



# Dictionary To Practice With
post = {
    "title": "Learning Intermediate Python",
    "author": "  DeVEloPeR123  ",
    "stats": {
        "likes": 25,
        "comments": 15
    }
}

# Define Values Through Function Calls
if __name__ == "__main__":
    author = normalize_author(post["author"])
    total_interactions = calculate_interactions(post["stats"]["likes"], post["stats"]["comments"])
    validated_title = validate_title(post["title"])

    # Output
    print("=== Blog Utilities ===")
    print()

    print(f" Valid Title: {validated_title}")
    print(f" Normalized Author: {author}")
    print(f"Total Interactions: {total_interactions}")
    print(f"Rounded Number: {math.ceil(4.3)}")
