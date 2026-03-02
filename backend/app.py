from flask import Flask, jsonify, request
from flask_cors import CORS

import db

app = Flask(__name__)
CORS(app)

# Instructions:
# - Use the functions in backend/db.py in your implementation.
# - You are free to use additional data structures in your solution
# - You must define and tell your tutor one edge case you have devised and how you have addressed this

@app.route("/students")
def get_students():
    """
    Route to fetch all students from the database
    return: Array of student objects
    """
    return jsonify(db.get_all_students()), 200



@app.route("/students", methods=["POST"])
def create_student():
    """
    Route to create a new student
    param name: The name of the student (from request body)
    param course: The course the student is enrolled in (from request body)
    param mark: The mark the student received (from request body)
    return: The created student if successful
    """

    # Getting the request body - replace with your implementation
    student_data = request.json
    name = student_data.get("name")
    course = student_data.get("course")

    if not name or not course:
        return jsonify({"error": "Name and course are required"}), 404

    mark = student_data.get("mark", 0)
    student = db.insert_student(name, course, mark)
    
    return jsonify(student), 200


@app.route("/students/<int:student_id>", methods=["PUT"])
def update_student(student_id):
    """
    Route to update student details by id
    param name: The name of the student (from request body)
    param course: The course the student is enrolled in (from request body)
    param mark: The mark the student received (from request body)
    return: The updated student if successful
    """
    if not db.get_student_by_id(student_id):
        return jsonify({"error": "Student not found"}), 404

    student_data = request.json
    name = student_data.get("name")
    course = student_data.get("course")
    mark = student_data.get("mark")

    updated= db.update_student(student_id, name, course, mark)
    return jsonify(updated), 200

@app.route("/students/<int:student_id>", methods=["DELETE"])
def delete_student(student_id):
    """
    Route to delete student by id
    return: The deleted student
    """
    if not db.get_student_by_id(student_id):
        return jsonify({"error": "Student not found"}), 404
    
    deleted = db.delete_student(student_id)
    return jsonify(deleted), 200


@app.route("/stats")
def get_stats():
    """
    Route to show the stats of all student marks 
    return: An object with the stats (count, average, min, max)
    """
    students = db.get_all_students()
    if not students:
        return jsonify({
            "count": 0,
            "average": 0,
            "min": 0,
            "max": 0
        }), 200

    marks = [s["mark"] for s in students]
    count = len(marks)
    average = "%.2f" % (sum(marks) / count if count > 0 else 0)
    min_mark = min(marks)
    max_mark = max(marks)

    return jsonify({
        "count": count,
        "average": average,
        "min": min_mark,
        "max": max_mark
    }), 200

@app.route("/")
def health():
    """Health check."""
    return {"status": "ok"}


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
