from app import app

def test_add_student_form():
    response = app.test_client().get("/students/add")

    assert response.status_code == 200
    assert "<form" in response.text

    for field in ("name", "year", "rate"):
        assert f'name="{field}"' in response.text