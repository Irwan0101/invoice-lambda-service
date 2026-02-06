from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)

def test_generate_invoice():
    res = client.post(
        "/generate-invoice",
        json={
            "customer_name": "Test",
            "guide_name": "Guide",
            "date": "2026-04-05",
            "price": 100,
            "currency": "USD"
        }
    )

    assert res.status_code == 200
    assert res.headers["content-type"] == "application/pdf"
