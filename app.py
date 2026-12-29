
from flask import Flask, jsonify

app = Flask(__name__)

employees = [
    {"id": 1, "name": "Arup", "role": "DevOps Engineer"},
    {"id": 2, "name": "Rahul", "role": "Linux Administrator"},
    {"id": 3, "name": "Amit", "role": "Cloud Engineer"}
]

@app.route("/")
def home():
    return "Welcome to Python Employee Management Application!"

@app.route("/employees")
def get_employees():
    return jsonify(employees)

@app.route("/health")
def health():
    return jsonify({
        "status": "UP",
        "application": "Employee Management"
    })

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
