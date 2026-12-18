from app import app
from flask import render_template


def test_students_page_lists_students():
    response = app.test_client().get("/students")
    
    assert response.status_code == 200
    assert "Noah - Year 12 - $60.00/hr" in response.text
    assert "Ava - Year 10 - $50.00/hr" in response.text
    assert "Oliver - Year 9 - $45.00/hr" in response.text
    assert "Mia - Year 11 - $55.00/hr" in response.text
    assert "<h1>Students</h1>" in response.text

def test_empty_student_list():
    with app.test_request_context("/students"):
        html = render_template(
            "students.html", 
            title="Students",
            students=[]
        )
        
    assert "<p>No students currently</p>" in html
    assert "<ul>" not in html

def test_homepage_valid():
    response = app.test_client().get("/")
    
    assert response.status_code == 200