import pytest
from fastapi.testclient import TestClient
from main import app

client = TestClient(app)

def test_health_check():
    """Test the health check endpoint"""
    response = client.get("/api/health")
    assert response.status_code == 200
    assert response.json() == {"status": "healthy", "message": "AI Textbook API is running"}

def test_root_endpoint():
    """Test the root endpoint"""
    response = client.get("/")
    assert response.status_code == 200
    data = response.json()
    assert "message" in data
    assert "docs" in data
    assert "health" in data

def test_get_all_chapters():
    """Test getting all textbook chapters"""
    response = client.get("/api/textbook/chapters")
    assert response.status_code == 200
    data = response.json()
    assert "chapters" in data
    assert len(data["chapters"]) > 0

def test_get_specific_chapter():
    """Test getting a specific textbook chapter"""
    # First get available chapters
    chapters_response = client.get("/api/textbook/chapters")
    chapters = chapters_response.json()["chapters"]

    if chapters:
        chapter_id = chapters[0]["id"]
        response = client.get(f"/api/textbook/chapters/{chapter_id}")
        assert response.status_code == 200
        data = response.json()
        assert "id" in data
        assert "title" in data
        assert "content" in data

def test_ai_query():
    """Test the AI query endpoint"""
    # Test with a simple query
    response = client.post(
        "/api/ai/query",
        json={"query": "What is Physical AI?"}
    )
    assert response.status_code == 200
    data = response.json()
    assert "response" in data
    assert "source_chapters" in data
    # The response should contain information about Physical AI
    assert "physical" in data["response"].lower() or "ai" in data["response"].lower()