todos = [
    {
        "id": 1,
        "task": "Learn HTML"
    }
]

def get_all_todos():
    return todos

def add_todo(task):

    new_todo = {
        "id": len(todos) + 1,
        "task": task
    }

    todos.append(new_todo)

    return new_todo

def update_todo(todo_id, updated_task):

    for todo in todos:

        if todo["id"] == todo_id:

            todo["task"] = updated_task

            return todo

    return None

def delete_todo(todo_id):

    for todo in todos:

        if todo["id"] == todo_id:

            todos.remove(todo)

            return True

    return False