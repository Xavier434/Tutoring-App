from flask import Flask

app = Flask(__name__)


@app.route("/")
def home():
    print("hi")
    return "<h1>Welcome</h1>\n<p>This is my tutoring app</p>"

@app.route("/students")
def students():
    return "student page"

@app.route("/lessons")
def lessons():
    return "lesson page"

@app.route("/dashboard")
def dashboard():
    return "dashboard"