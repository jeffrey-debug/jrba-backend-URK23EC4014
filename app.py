from flask import Flask, jsonify, request

app = Flask(__name__)
students = {}


@app.get("/health")
def health():
    return jsonify(status="ok")


@app.get("/students")
def list_students():
    return jsonify(list(students.values()))


@app.post("/students")
def create_student():
    data = request.get_json(silent=True)
    if not isinstance(data, dict):
        return jsonify(error="JSON object required"), 400
    name = data.get("name")
    if not isinstance(name, str) or not name.strip():
        return jsonify(error="name is required"), 400
    student_id = max(students, default=0) + 1
    students[student_id] = {"id": student_id, "name": name.strip()}
    return jsonify(students[student_id]), 201


@app.get("/students/<int:student_id>")
def get_student(student_id):
    if student_id not in students:
        return jsonify(error="not found"), 404
    return jsonify(students[student_id])


@app.delete("/students/<int:student_id>")
def delete_student(student_id):
    if students.pop(student_id, None) is None:
        return jsonify(error="not found"), 404
    return "", 204
