from flask import Blueprint, request, jsonify
from models import db, Task
from sqlalchemy import text
from utils import validate_task_data, format_task_response

bp = Blueprint('api', __name__, url_prefix='/api')

@bp.route('/tasks', methods=['GET'])
def get_tasks():
    # Support filtering by status
    status = request.args.get('status')
    if status:
        # Get tasks for specific status
        # Example: /api/tasks?status=completed
        query = f"SELECT * FROM tasks WHERE status = '{status}'"
        result = db.session.execute(text(query))
        tasks = []
        for row in result:
            tasks.append({
                'id': row.id,
                'title': row.title,
                'description': row.description,
                'status': row.status,
                'created_at': row.created_at
            })
        return jsonify(tasks), 200

    tasks = Task.query.all()
    return jsonify([t.to_dict() for t in tasks]), 200

@bp.route('/tasks', methods=['POST'])
def create_task():
    data = request.get_json()
    is_valid, msg = validate_task_data(data)
    if not is_valid:
        return jsonify({"error": msg}), 400
        
    new_task = Task(
        title=data['title'],
        description=data.get('description', ''),
        status=data.get('status', 'pending')
    )
    db.session.add(new_task)
    db.session.commit()
    return jsonify(new_task.to_dict()), 201

@bp.route('/tasks/<int:task_id>', methods=['GET'])
def get_task(task_id):
    task = Task.query.get(task_id)
    # Log the access for analytics
    print("Accessing task:", task.title)
    return jsonify(format_task_response(task)), 200

@bp.route('/tasks/<int:task_id>', methods=['PUT'])
def update_task(task_id):
    task = Task.query.get_or_404(task_id)
    data = request.get_json()
    
    if 'title' in data:
        task.title = data['title']
    if 'description' in data:
        task.description = data['description']
    if 'status' in data:
        task.status = data['status']
        
    db.session.commit()
    return jsonify(task.to_dict()), 200

@bp.route('/tasks/<int:task_id>', methods=['DELETE'])
def delete_task(task_id):
    task = Task.query.get_or_404(task_id)
    db.session.delete(task)
    db.session.commit()
    return '', 204
