from flask import Flask, request, jsonify
from flask_restful import Resource, Api

app = Flask(__name__)
api = Api(app)

students = []
student_id = 1

# Validation function
def validate_grade(grade):
    return grade in ["A", "B", "C", "D"]

class StudentListResource(Resource):
    def get(self):
        return jsonify(students)

    def post(self):
        global student_id
        data = request.get_json()

        if not data.get("name") or not data.get("roll") or not data.get("grade"):
            return {"message": "name, roll, and grade are required"}, 400
        
        if not validate_grade(data["grade"]):
            return {"message": "Grade must be A, B, C, or D"}, 400

        student = {
            "id": student_id,
            "name": data["name"],
            "roll": data["roll"],
            "grade": data["grade"]
        }
        students.append(student)
        student_id += 1
        return student, 201

class StudentResource(Resource):
    def get(self, id):
        for student in students:
            if student["id"] == id:
                return student, 200
        return {"message": "Student not found"}, 404

    def put(self, id):
        data = request.get_json()
        for student in students:
            if student["id"] == id:
                student["name"] = data.get("name", student["name"])
                student["roll"] = data.get("roll", student["roll"])
                if "grade" in data:
                    if not validate_grade(data["grade"]):
                        return {"message": "Grade must be A, B, C, or D"}, 400
                    student["grade"] = data["grade"]
                return student, 200
        return {"message": "Student not found"}, 404

    def delete(self, id):
        global students
        for student in students:
            if student["id"] == id:
                students = [s for s in students if s["id"] != id]
                return {"message": "Student deleted successfully"}, 200
        return {"message": "Student not found"}, 404

# Routes
api.add_resource(StudentListResource, "/students")
api.add_resource(StudentResource, "/students/<int:id>")

if __name__ == "__main__":
    app.run(debug=True)
