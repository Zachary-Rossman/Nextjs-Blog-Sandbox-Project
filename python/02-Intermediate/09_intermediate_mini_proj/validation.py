def validate_title(title: str) -> bool:
    # At least 5 characters after stripping whitespace
    return len(title.strip()) >= 5

def validate_body(body: str) -> bool:
    # At least 10 characters after stripping whitespace
    return len(body.strip()) >= 10

def validate_author(author: str) -> bool:
    # At least 5 characters after stripping whitespace
    return len(author.strip()) >= 5

def normalize_author(author: str) -> str:
    # Lowercase with surrounding whitespace removed
    return author.strip().lower()
