from app import app


def test_generate_endpoint_returns_curriculum_structure():
    client = app.test_client()
    payload = {
        "skill": "Machine Learning",
        "education_level": "Masters",
        "semesters": 2,
        "weekly_hours": 20,
        "industry_focus": "AI",
    }
    response = client.post('/api/generate', json=payload)
    assert response.status_code == 200
    data = response.get_json()
    assert data['program_title']
    assert len(data['semesters']) == 2
    assert len(data['semesters'][0]['courses']) == 3


def test_export_pdf_returns_pdf_bytes():
    client = app.test_client()
    curriculum = {
        "program_title": "Test Program",
        "industry_focus": "AI",
        "duration": "2 semesters",
        "weekly_hours": 20,
        "semesters": [
            {
                "semester": 1,
                "weekly_hours_suggestion": 20,
                "courses": [
                    {
                        "name": "Course 1",
                        "credits": 4,
                        "description": "Desc",
                        "topics": ["A", "B"],
                    }
                ],
            }
        ],
        "capstone_guidelines": ["One"],
    }
    response = client.post('/api/export-pdf', json=curriculum)
    assert response.status_code == 200
    assert response.mimetype == 'application/pdf'
