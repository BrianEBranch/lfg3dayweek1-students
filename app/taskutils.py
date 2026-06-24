"""TaskFlow task utilities — STARTER (Module 02).

Complete the TODOs and FIX the mutable-default-argument bug in add_tag.
A reference implementation lives in code/module-02-example.py.

Run:
    python code/module-02-starter.py
"""

from __future__ import annotations
from app.text_utils import clean_title, normalize_text
import os

ALLOWED_PRIORITIES = {"low", "medium", "high"}



class InvalidTaskError(ValueError):
    """Raised when a task record is missing required fields."""

class Task:
    def __init__(self, title: str, priority: str = "medium"):
        self.title = title
        self.priority = priority
        self.done = False
        
    def complete(self) -> None:
        self.done = True
    
    def __repr__(self) -> str:
        return f"Task(title='{self.title!r}', priority='{self.priority!r}', done={self.done})"

def parse_task(record: dict) -> dict:
    """Normalize a raw task record; raise InvalidTaskError on bad input."""
    # TODO: strip the title, reject empty/missing titles with InvalidTaskError,
    #       normalize priority to an allowed value, and return a clean dict
    #       shaped like {"title": ..., "priority": ..., "done": False}.
    if not record.get("title"):
        raise InvalidTaskError("Task must have a title")
    
    title = clean_title(record["title"])
    
    if len(title) > 200:
        raise InvalidTaskError("Task title must be 200 characters or less")
    
    priority = normalize_text(record["priority"])
    if priority not in ALLOWED_PRIORITIES:
        priority = "medium"
        
    return {"title": title, "priority": priority, "done": False}

def priority_score(priority: str) -> int:
    """Return a numeric weight for sorting tasks by priority."""
    # TODO: map low/medium/high -> 1/2/3 and default unknown values to 0.
    weights = {"low": 1, "medium": 2, "high": 3}
    return weights.get(priority, 0)

def sort_tasks(tasks: list[dict]) -> list[dict]:
    """Sort tasks by priority."""
    return sorted(tasks, key=lambda task: priority_score(task["priority"]), reverse=True)

# 🧩 Debug/Fix: this function has the classic mutable-default-argument bug.
# The default list is created ONCE at definition time and shared by every call,
# so tags accumulate across separate calls.
def add_tag(tag, tags=None):
    if tags is None:
        tags = []
        
    tags.append(tag)
    return tags

def high_priority_titles(tasks: list[dict]) -> list[str]:
    return [task["title"] for task in tasks if task["priority"] == "high"]



if __name__ == "__main__":
    # Demonstrate the bug: three independent calls should each return ["urgent"],
    # but the buggy version accumulates them across calls.
    print(add_tag("urgent"))   # expected: ['urgent']
    print(add_tag("urgent"))   # buggy:    ['urgent', 'urgent']
    print(add_tag("urgent"))   # buggy:    ['urgent', 'urgent', 'urgent']
    test1 = {'title': 'Ship release', 'priority': 'high', 'done': False}
    test2 = {"title": "", "priority": "low"}
    test3 = {"priority": "medium"} 
    
    print(parse_task(test1))
    print(parse_task(test2))
    print(parse_task(test3))