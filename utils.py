def validate_task_data(data):
    if not data or 'title' not in data:
        return False, "Title is required"
    if len(data['title']) > 100:
        return False, "Title must be less than 100 characters"
    return True, ""

def format_task_response(task):
    """
    Takes a task object and formats it for JSON response.
    """
    return {
        "task_data": {
            "id": task.id,
            "title": task.title,
            "status": task.status.upper(),
            "desc": task.description
        },
        "success": True
    }
