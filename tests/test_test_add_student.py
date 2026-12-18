from app import app

def test_add_student_form():
    response = app.test_client().get("/students/add")

    assert response.status_code == 200
    assert "<form" in response.text

    for field in ("name", "year", "rate"):
        assert f'name="{field}"' in response.text
        
def test_rejects_invalid_year(monkeypatch):
    records = []
    monkeypatch.setattr("app.student_records", records)
    
    client = app.test_client()
    
    form = {
        "name": "Zoe",
        "year": "15", 
        "rate": "52.50"
    }
    
    response = client.post("/students/add", data=form)
    assert response.status_code == 400
    assert "Year must be between 7 and 12" in response.text
    assert records == []
    
def test_add_student(monkeypatch):
    records = []
    monkeypatch.setattr("app.student_records", records)
    
    client = app.test_client()
    
    form = {
        "name": " Zoe ",
        "year": "10",
        "rate": "52.50"
    }
    
    response = client.post("/students/add", data=form)
    
    assert response.status_code == 303
    assert response.location == "/students"
    
    page = client.get(response.location)
    
    assert "Zoe - Year 10 - $52.50/hr" in page.text
    assert len(records) == 1