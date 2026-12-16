import json
from pathlib import Path
from schemas import Post

def load_posts(file_path: Path) -> list[Post]:
    # Deserialize JSON file and return the collection
    # If file doesn't exist, return empty list
    # If JSON is malformed or the top level value isn't a list, raise appropriate exception
    print()

def save_posts(
        file_path: Path,
        posts: list[Post]
) -> None:
    # Serialize entire supplied collection into the JSON file with 4 spaces of indentation
    print()
