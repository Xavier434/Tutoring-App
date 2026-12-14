from flask import Flask, render_template

app = Flask(__name__)


@app.route("/")
def home():
    print("hi")
    return render_template("home.html", title="Welcome")


@app.route("/students")
def students():
    return "student page"


@app.route("/lessons")
def lessons():
    return "lesson page"


@app.route("/dashboard")
def dashboard():
    return "dashboard"