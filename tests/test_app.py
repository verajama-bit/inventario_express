from src.app import app


def test_health():
    client = app.test_client()
    res = client.get("/health")
    assert res.status_code == 200
    assert res.get_json() == {"status": "ok", "message": "Sistema de inventario activo"}


def test_products():
    client = app.test_client()
    res = client.get("/products")
    data = res.get_json()
    assert res.status_code == 200
    assert len(data) >= 2
    assert data[0]["name"] == "Arroz"
