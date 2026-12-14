"""GET /tickets/{id} endpointaren proba dedikatuak."""


def ticket_payload(**overrides):
    """Proba-payload sintetikoa sortu."""
    data = {
        "title": "Inprimagailuak ez du inprimatzen",
        "description": "Lanak ilaran geratzen dira.",
        "status": "open",
        "priority": "medium",
        "assignee": "mikel",
    }
    data.update(overrides)
    return data


def test_get_ticket_returns_full_payload(client):
    created = client.post("/tickets", json=ticket_payload()).json()

    response = client.get(f"/tickets/{created['id']}")

    assert response.status_code == 200
    body = response.json()
    assert body["id"] == created["id"]
    assert body["title"] == "Inprimagailuak ez du inprimatzen"
    assert body["description"] == "Lanak ilaran geratzen dira."
    assert body["status"] == "open"
    assert body["priority"] == "medium"
    assert body["assignee"] == "mikel"
    assert body["created_at"]
    assert body["updated_at"]
    assert body == created


def test_get_ticket_404_for_unknown_id(client):
    response = client.get("/tickets/424242")

    assert response.status_code == 404
    assert response.json()["detail"] == "Ticket ez da aurkitu"


def test_get_ticket_404_for_zero_and_negative_id(client):
    assert client.get("/tickets/0").status_code == 404
    assert client.get("/tickets/-1").status_code == 404


def test_get_ticket_422_for_non_integer_id(client):
    response = client.get("/tickets/abc")

    assert response.status_code == 422


def test_get_ticket_404_after_delete(client):
    ticket_id = client.post("/tickets", json=ticket_payload()).json()["id"]

    assert client.delete(f"/tickets/{ticket_id}").status_code == 204
    assert client.get(f"/tickets/{ticket_id}").status_code == 404


def test_get_ticket_does_not_change_state(client):
    created = client.post("/tickets", json=ticket_payload()).json()

    client.get(f"/tickets/{created['id']}")

    assert client.get(f"/tickets/{created['id']}").json() == created
