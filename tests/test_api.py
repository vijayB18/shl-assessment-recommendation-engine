from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)


def test_root():
    response = client.get("/")
    assert response.status_code == 200
    assert "message" in response.json()


def test_health():
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json()["status"] == "ok"


def test_recommend_valid():
    payload = {
        "job_role": "Data Scientist",
        "skills": ["Python", "Machine Learning"],
        "industry": "Technology",
        "experience_level": "Mid"
    }

    response = client.post("/recommend", json=payload)

    assert response.status_code == 200
    data = response.json()

    assert "recommendations" in data
    assert len(data["recommendations"]) > 0
    assert data["recommendations"][0]["similarity_score"] > 0


def test_recommend_invalid():
    payload = {
        "job_role": "Data Scientist"
    }

    response = client.post("/recommend", json=payload)

    assert response.status_code == 422