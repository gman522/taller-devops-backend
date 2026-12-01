from flask import Flask, jsonify, request
from flask_cors import CORS

app = Flask(__name__)
CORS(app)

tasks = []
next_id = 1


@app.get("/api/tasks")
def get_tasks():
    return jsonify(tasks), 200


@app.post("/api/tasks")
def create_task():
    global next_id

    data = request.get_json(silent=True) or {}
    title = data.get("title", "")

    if not isinstance(title, str) or not title.strip():
        return jsonify({"error": "El título es obligatorio"}), 400

    task = {
        "id": next_id,
        "title": title.strip(),
        "completed": False
    }

    tasks.append(task)
    next_id += 1

    return jsonify(task), 201


@app.patch("/api/tasks/<int:task_id>")
def complete_task(task_id):
    for task in tasks:
        if task["id"] == task_id:
            task["completed"] = True
            return jsonify(task), 200

    return jsonify({"error": "Tarea no encontrada"}), 404


@app.delete("/api/tasks/<int:task_id>")
def delete_task(task_id):
    for task in tasks:
        if task["id"] == task_id:
            tasks.remove(task)
            return jsonify({"message": "Tarea eliminada"}), 200

    return jsonify({"error": "Tarea no encontrada"}), 404


@app.get("/api/health")
def health():
    return jsonify({"status": "ok"}), 200


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)