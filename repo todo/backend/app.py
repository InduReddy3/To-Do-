from flask import Flask, jsonify, request
from flask_cors import CORS

from repository.todo_repository import (
    get_all_todos,
    add_todo,
    update_todo,
    delete_todo
)

app = Flask(__name__)

CORS(app)

@app.route("/")
def home():
    return "Flask Backend Running"

@app.route("/todos", methods=["GET"])
def get_todos():

    return jsonify(get_all_todos())

@app.route("/todos", methods=["POST"])
def create_todo():

    body = request.json

    task = body["task"]

    return jsonify(add_todo(task))

@app.route("/todos/<int:id>", methods=["PUT"])
def edit_todo(id):

    body = request.json

    updated_task = body["task"]

    updated = update_todo(id, updated_task)

    return jsonify(updated)

@app.route("/todos/<int:id>", methods=["DELETE"])
def remove_todo(id):

    delete_todo(id)

    return jsonify({
        "message": "Task Deleted"
    })

if __name__ == "__main__":
    app.run(debug=True)
