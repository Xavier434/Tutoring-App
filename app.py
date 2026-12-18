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
    
    if request.method == "POST":
        name = request.form.get("name", "").strip()
        if not name:
            return render_template(
                "add_student.html", 
                title="Add Student",
                error="Please enter a name"
            ), 400
        year = request.form.get("year", type=int)
        if year is None or not 7 <= year <= 12:
            return render_template(
                "add_student.html",
                title="Add Student",
                error="Year must be between 7 and 12"
            ), 400
        rate = request.form.get("rate", type=float)
        if rate is None or not 0 <= rate < float("inf") or round (rate, 2) != rate:
            return render_template(
                "add_student.html",
                title="Add Student",
                error="Please enter a non negative rate in dollars and cents"
            ), 400
        student_records.append({
            "name": name,
            "year": year,
            "rate": rate
        })
        return redirect(url_for("students"), code=303)
    
    return render_template(
        "add_student.html",
        title="Add Student"
    )
    
    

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