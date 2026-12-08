def calculate_interactions(likes, comments):
    return likes + comments

def normalize_author(author):
    return author.strip().lower()

def validate_title(title):
    return len(title.strip()) >= 5