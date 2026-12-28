from app import app, apply_discount


def test_discount():
    assert apply_discount(1000, 10) == 900


def test_health():
    response = app.test_client().get("/health")
    assert response.status_code == 200
    assert response.json["status"] == "ok"


def test_invalid_discount():
    response = app.test_client().get("/price/1000/discount/150")
    assert response.status_code == 400
