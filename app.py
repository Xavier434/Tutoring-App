from flask import Flask, render_template, request, redirect, url_for

app = Flask(__name__)

student_records = [
        {"name": "Ava", "year": 10, "rate": 50},
        {"name": "Noah", "year": 12, "rate": 60},
        {"name": "Oliver", "year": 9, "rate": 45},
        {"name": "Mia", "year": 11, "rate": 55},
    ]

@app.route("/")
def home():
    return render_template("home.html", title="Welcome")


@app.route("/students")
def students():
    return render_template("students.html", title="Students", students=student_records)

@app.route("/students/add", methods=["GET", "POST"])
def add_student():
    
    
    
    return render_template("add_student.html", title="Add Student")
    
    

@app.route("/lessons")
def lessons():
    return render_template(
        "lessons.html",
        title="Lessons"
    )


@app.route("/dashboard")
def dashboard():
    return render_template(
        "dashboard.html",
        title="Dashboard"
    )