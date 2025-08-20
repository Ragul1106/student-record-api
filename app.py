from flask import Flask, request
from flask_restful import Resource, Api
from werkzeug.exceptions import abort

app = Flask(__name__)
api = Api(app)

students = {}
student_id_counter = 1

VALID_GRADES = {"A", "B", "C", "D"}

class StudentListResource(Resource):
    def get(self):
        return {"students": students}, 200

    def post(self):
        global student_id_counter
        data = request.get_json(silent=True) or {}

        name = data.get("name")
        roll = data.get("roll")
        grade = data.get("grade")

        if not name or not roll or not grade:
            return {"message": "name, roll, and grade are required"}, 400

        if grade not in VALID_GRADES:
            return {"message": "grade must be one of A, B, C, or D"}, 400

        student_id = student_id_counter
        students[student_id] = {
            "id": student_id,
            "name": name,
            "roll": roll,
            "grade": grade
        }
        student_id_counter += 1

        return {"message": "Student created", "student": students[student_id]}, 201


class StudentResource(Resource):
    def get(self, student_id):
        student = students.get(student_id)
        if not student:
            return {"message": "Student not found"}, 404
        return student, 200

    def put(self, student_id):
        student = students.get(student_id)
        if not student:
            return {"message": "Student not found"}, 404

        data = request.get_json(silent=True) or {}
        name = data.get("name", student["name"])
        roll = data.get("roll", student["roll"])
        grade = data.get("grade", student["grade"])

        if grade not in VALID_GRADES:
            return {"message": "grade must be one of A, B, C, or D"}, 400

        student.update({"name": name, "roll": roll, "grade": grade})
        return {"message": "Student updated", "student": student}, 200

    def delete(self, student_id):
        if student_id not in students:
            return {"message": "Student not found"}, 404
        del students[student_id]
        return {"message": "Student deleted"}, 200

api.add_resource(StudentListResource, "/students")
api.add_resource(StudentResource, "/students/<int:student_id>")


if __name__ == "__main__":
    app.run(debug=True)
