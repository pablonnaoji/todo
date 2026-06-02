import pytest
from todo import TodoList


@pytest.fixture
def todo():
    return TodoList()


def test_add_task(todo):
    task = todo.add_task("Buy groceries")
    assert task["description"] == "Buy groceries"
    assert task["completed"] == False


def test_list_tasks(todo):
    todo.add_task("Task 1")
    todo.add_task("Task 2")
    assert len(todo.list_tasks()) == 2


def test_complete_task(todo):
    todo.add_task("Finish homework")
    todo.complete_task(0)
    assert todo.list_tasks()[0]["completed"] == True


def test_complete_task_invalid_index(todo):
    with pytest.raises(IndexError):
        todo.complete_task(0)


def test_remove_task(todo):
    todo.add_task("Clean room")
    todo.remove_task(0)
    assert len(todo.list_tasks()) == 0


def test_remove_task_invalid_index(todo):
    with pytest.raises(IndexError):
        todo.remove_task(5)
