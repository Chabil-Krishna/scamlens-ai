from fastapi.testclient import TestClient
from backend.main import app

client = TestClient(app)


def test_health():
    response = client.get("/api/health")
    assert response.status_code == 200
    assert response.json()["status"] == "healthy"


def test_text_scan():
    response = client.post(
        "/api/scan/text",
        json={"message": "URGENT! Update your KYC and share your OTP."}
    )
    assert response.status_code == 200
    data = response.json()
    assert 0 <= data["risk_score"] <= 100
    assert data["risk_level"] in ["Low", "Medium", "High"]
    assert "warning_signs" in data


def test_empty_message():
    response = client.post(
        "/api/scan/text",
        json={"message": ""}
    )
    assert response.status_code == 422


def test_whitespace_message():
    response = client.post(
        "/api/scan/text",
        json={"message": "   "}
    )
    assert response.status_code == 400


def test_url_scan():
    response = client.post(
        "/api/scan/url",
        json={"url": "http://paypal-account-verify.example.com/login"}
    )
    assert response.status_code == 200
    assert response.json()["risk_level"] == "High"


def test_invalid_url():
    response = client.post(
        "/api/scan/url",
        json={"url": "ftp://example.com"}
    )
    assert response.status_code == 400


def test_invalid_image():
    response = client.post(
        "/api/scan/image",
        files={"file": ("test.txt", b"Invalid image", "text/plain")}
    )
    assert response.status_code == 415


def test_corrupted_image():
    response = client.post(
        "/api/scan/image",
        files={"file": ("test.png", b"Invalid image", "image/png")}
    )
    assert response.status_code == 400


def test_metrics():
    response = client.get("/api/metrics")
    assert response.status_code == 200
    assert "best_model" in response.json()
    assert "test_metrics" in response.json()