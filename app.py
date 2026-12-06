
from flask import Flask, jsonify

app = Flask(__name__)

students = [
    {
        "id": 1,
        "name": "Nguyen Van An",
        "class": "D24KTPM02",
        "major": "Software Engineering"
    },
    {
        "id": 2,
        "name": "Tran Thi Binh",
        "class": "D24KTPM02",
        "major": "Information Technology"
    },
    {
        "id": 3,
        "name": "Le Van Cuong",
        "class": "D24KTPM02",
        "major": "Software Engineering"
    }
]

@app.route("/")
def home():
    return """
    <!DOCTYPE html>
    <html>
    <head>
        <title>Student Management</title>
    </head>
    <body>
        <h1>Student Management System</h1>
        <p>Flask application running on Amazon EKS.</p>
        <a href="/students">View Students</a>
    </body>
    </html>
    """

@app.route("/students")
def get_students():
    return jsonify({
        "success": True,
        "message": "Get students successfully",
        "total": len(students),
        "data": students
    })

@app.route("/health")
def health():
    return jsonify({
        "status": "healthy"
    })

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
