from flask import Blueprint, request, jsonify

from flask_jwt_extended import jwt_required, get_jwt_identity

from app.extensions import db
from app.models import Task

tasks = Blueprint("tasks", __name__)


@tasks.route("/", methods=["POST"])
@jwt_required()
def create_task():

    data = request.get_json()

    if not data:
        return jsonify({"message": "No JSON data"}), 400

    title = data.get("title")
    description = data.get("description")
    status = data.get("status", "Pending")
    priority = data.get("priority", "Medium")

    if not title:
        return jsonify({"message": "Title is required"}), 400

    task = Task(
        title=title,
        description=description,
        status=status,
        priority=priority,
        user_id=int(get_jwt_identity())
    )

    db.session.add(task)
    db.session.commit()

    return jsonify({
        "message": "Task created successfully",
        "task_id": task.id
    }), 201
@tasks.route("/", methods=["GET"])
@jwt_required()
def get_tasks():

    user_id = int(get_jwt_identity())

    tasks = Task.query.filter_by(user_id=user_id).all()

    task_list = []

    for task in tasks:

        task_list.append({

            "id": task.id,
            "title": task.title,
            "description": task.description,
            "status": task.status,
            "priority": task.priority,
            "created_at": task.created_at.strftime("%Y-%m-%d %H:%M:%S")

        })

    return jsonify(task_list), 200
@tasks.route("/<int:task_id>", methods=["PUT"])
@jwt_required()
def update_task(task_id):

    user_id = int(get_jwt_identity())

    task = Task.query.filter_by(
        id=task_id,
        user_id=user_id
    ).first()

    if not task:
        return jsonify({
            "message": "Task not found"
        }), 404

    data = request.get_json()

    if "title" in data:
        task.title = data["title"]

    if "description" in data:
        task.description = data["description"]

    if "status" in data:
        task.status = data["status"]

    if "priority" in data:
        task.priority = data["priority"]

    db.session.commit()

    return jsonify({
        "message": "Task updated successfully"
    }), 200
@tasks.route("/<int:task_id>", methods=["DELETE"])
@jwt_required()
def delete_task(task_id):

    user_id = int(get_jwt_identity())

    task = Task.query.filter_by(
        id=task_id,
        user_id=user_id
    ).first()

    if not task:
        return jsonify({
            "message": "Task not found"
        }), 404

    db.session.delete(task)
    db.session.commit()

    return jsonify({
        "message": "Task deleted successfully"
    }), 200