import json
from pathlib import Path
from schemas import Post

FILE_PATH = Path(__file__).resolve().parent / "posts.json"

def load_posts(file_path: Path) -> list[Post]:
    try:
        # Open JSON file in read mode
        with open(file_path, "r", encoding="utf-8") as file:
            return json.load(file)
    except FileNotFoundError:
        return[]

def save_posts(
        file_path: Path,
        posts: list[Post]
) -> None:
    # Serialize entire supplied collection into the JSON file with 4 spaces of indentation
    with open(file_path, "w", encoding="utf-8") as file:
        json.dump(posts, file, indent=4)
