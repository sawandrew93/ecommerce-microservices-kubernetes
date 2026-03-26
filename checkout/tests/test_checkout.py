import json
from checkout import app

def test_checkout_empty_cart(monkeypatch):
    # Monkeypatch requests.get to simulate empty cart
    def fake_cart(url):
        class Resp:
            def json(self):
                return {"cart": []}
        return Resp()

    def fake_catalog(url):
        class Resp:
            def json(self):
                return [{"id": "1", "name": "Widget", "price": 10}]
        return Resp()

    monkeypatch.setattr("checkout.requests.get", fake_cart)
    monkeypatch.setattr("checkout.requests.get", fake_catalog)

    client = app.test_client()
    resp = client.post("/checkout/alice")
    data = json.loads(resp.data)

    assert resp.status_code == 200
    assert data["user"] == "alice"
    assert data["items"] == []
    assert data["total"] == 0

