from app import app


def test_students_page_lists_students():
    response = app.test_client().get("/students")
    
    assert response.status_code == 200
    assert "Ava" in response.text
    assert "Noah" in response.text
    assert "Oliver" in response.text
    assert "Mia" in response.text
    assert "60" in response.text
    assert "Students" in response.text
    
def test_homepage_valid():
    response = app.test_client().get("/")
    
    assert response.status_code == 200