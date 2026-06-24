import pytest
from app.taskutils import parse_task, InvalidTaskError

#happy_path
def test_parse_task_valid_returns_normalized():
    #arrange
    record = {"title": "  Deploy API ", "priority": "HIGH", "done": False}
    #act
    task = parse_task(record)
    #assert
    assert task == {"title": "Deploy API", "priority": "high", "done": False}
    
#negative
def test_parse_task_invalid_raises_error():
    #arrange
    record = {"title": "", "priority": "INVALID", "done": False}
    #act & assert
    with pytest.raises(InvalidTaskError):
        parse_task(record)

#edge case
# def test_parse_task_empty_title_raises_error():
#     #arrange
#     record = {"title": "  ", "priority": "HIGH", "done": False}
#     #act & assert
#     with pytest.raises(InvalidTaskError):
#         parse_task(record)
        
#boundary
def test_parse_task_max_length_title_raises_error():
    #arrange
    record = {"title": "a" * 256, "priority": "HIGH", "done": False}
    #act & assert
    with pytest.raises(InvalidTaskError):
        parse_task(record)