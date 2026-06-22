def slugify_titlte(title: str) -> str:
    """Convert title to a URL-safe slug"""
    return "-".join(title.strip().lower().split())

def normalize_priority(priority: str) -> str:
    allowed = {"low", "medium", "high"}
    value = priority.strip().lower()
    return value if value in allowed else "medium"


if __name__ == "__main__":
    print(slugify_titlte("  Ship the Release  "))
    print(normalize_priority("URGENT"))