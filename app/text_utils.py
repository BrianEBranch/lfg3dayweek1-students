import os

def load_db_url() -> str:
    return os.getenv("DATABASE_URL")

def normalize_text(text: str) -> str:
    return text.strip().lower()

def slugify_title(title: str) -> str:
    """Convert title to a URL-safe slug"""
    return "-".join(title.strip().lower().split())

def normalize_priority(priority: str) -> str:
    allowed = {"low", "medium", "high"}
    value = priority.strip().lower()
    return value if value in allowed else "medium"

def clean_title(title: str) -> str:
    cleaned = title.strip()
    if not cleaned:
        raise ValueError("Title cannot be empty")

    return cleaned

if __name__ == "__main__":
    clean_title(" ")