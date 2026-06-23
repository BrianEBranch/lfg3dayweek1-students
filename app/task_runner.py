"""Refactored version of module-01-starter.py  Module 01 Lab Task 5 solution.The original script was a top-to-bottom blob with an inline secret andcopy-pasted logic. This refactor:  - Reads DATABASE_URL from the environment (never hardcoded).  - Delegates slug and priority logic to single-responsibility functions.  - Is importable  no side-effects at module scope.Run:    python app/task_runner.py"""
from __future__ import annotations
import osfrom app.text_utils 
import normalize_priority, slugify_titledef

def get_database_url() -> str:
    """Return the database URL from the environment.

    Raises:
        RuntimeError: if DATABASE_URL is not set.
    """
    url = os.environ.get("DATABASE_URL")
    if not url:
        raise RuntimeError("DATABASE_URL environment variable is not set")
    return url

def process_tasks(tasks: list[dict]) -> None:
    """Print the slug and normalized priority for each task."""
    for task in tasks:
        slug = slugify_title(task["title"])
        priority = normalize_priority(task["priority"])
        print(f"slug: {slug}  priority: {priority}")

if __name__ == "__main__":
    db_url = get_database_url()
    print(f"connecting to: {db_url}")
    sample_tasks = [
        {"title": "  Ship the Release  ", "priority": "URGENT"},
        {"title": "Write   the   Docs", "priority": "low"},
    ]
    process_tasks(sample_tasks)

def get_database_url() -> str:
    """Return the database URL from the environment.

    Raises:
        RuntimeError: if DATABASE_URL is not set.
    """
    url = os.environ.get("DATABASE_URL")
    if not url:
        raise RuntimeError("DATABASE_URL environment variable is not set")
    return url

def process_tasks(tasks: list[dict]) -> None:
    """Print the slug and normalized priority for each task."""
    for task in tasks:
        slug = slugify_title(task["title"])
        priority = normalize_priority(task["priority"])
        print(f"slug: {slug}  priority: {priority}")

if __name__ == "__main__":
    db_url = get_database_url()
    print(f"connecting to: {db_url}")
    sample_tasks = [
        {"title": "  Ship the Release  ", "priority": "URGENT"},
        {"title": "Write   the   Docs", "priority": "low"},
    ]
    process_tasks(sample_tasks)
