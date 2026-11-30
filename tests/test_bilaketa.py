"""E3 — Ticketen bilaketa: testak lehenago.

Erabili repoko `client` fixture-a (tests/conftest.py).
"""


def test_bilaketa_tituluan_egiten_du(client):
    client.post("/tickets", json={"title": "Ordainketa ez da egiten"})
    client.post("/tickets", json={"title": "Saioa hasteko errorea"})

    response = client.get("/tickets?q=ordainketa")

    assert response.status_code == 200
    assert [t["title"] for t in response.json()] == ["Ordainketa ez da egiten"]


def test_bilaketa_deskribapenean_ere_egiten_du(client):
    client.post(
        "/tickets",
        json={
            "title": "Saioa hasteko errorea",
            "description": "Ordainketa ez da prozesatzen.",
        },
    )
    client.post(
        "/tickets",
        json={"title": "Beste ticket bat", "description": "Kontua berrezartzeko eskaera."},
    )

    response = client.get("/tickets", params={"q": "ordainketa"})

    assert response.status_code == 200
    assert [t["title"] for t in response.json()] == ["Saioa hasteko errorea"]


def test_bilaketa_maiuskulak_minuskulak_bereizi_gabe(client):
    client.post("/tickets", json={"title": "ORDAINKETA atzeratua"})
    client.post("/tickets", json={"title": "Saioa hasteko errorea"})

    response = client.get("/tickets", params={"q": "ordainketa"})

    assert response.status_code == 200
    assert [t["title"] for t in response.json()] == ["ORDAINKETA atzeratua"]


def test_bilaketa_azpikatea_da(client):
    client.post("/tickets", json={"title": "Ordainketa ez da egiten"})
    client.post("/tickets", json={"title": "Saioa hasteko errorea"})

    response = client.get("/tickets", params={"q": "ainke"})

    assert response.status_code == 200
    assert [t["title"] for t in response.json()] == ["Ordainketa ez da egiten"]


def test_bilaketa_emaitzarik_gabea(client):
    client.post("/tickets", json={"title": "Ordainketa ez da egiten"})

    response = client.get("/tickets", params={"q": "ez dago horrelakorik"})

    assert response.status_code == 200
    assert response.json() == []


def test_bilaketa_q_hutsa_dena_itzultzen_du(client):
    client.post("/tickets", json={"title": "Ordainketa ez da egiten"})
    client.post("/tickets", json={"title": "Saioa hasteko errorea"})

    hutsa = client.get("/tickets", params={"q": ""})
    zuriuneak = client.get("/tickets", params={"q": "   "})

    assert hutsa.status_code == 200
    assert zuriuneak.status_code == 200
    assert len(hutsa.json()) == 2
    assert len(zuriuneak.json()) == 2


def test_bilaketa_zuriuneak_kentzen_ditu(client):
    client.post("/tickets", json={"title": "Ordainketa ez da egiten"})
    client.post("/tickets", json={"title": "Saioa hasteko errorea"})

    response = client.get("/tickets", params={"q": "   ordainketa   "})

    assert response.status_code == 200
    assert [t["title"] for t in response.json()] == ["Ordainketa ez da egiten"]


def test_bilaketa_status_iragazkiarekin_konbinatzen_da(client):
    client.post(
        "/tickets", json={"title": "Ordainketa ez da egiten", "status": "open"}
    )
    client.post(
        "/tickets", json={"title": "Ordainketa atzeratua", "status": "in_progress"}
    )
    client.post("/tickets", json={"title": "Saioa hasteko errorea", "status": "open"})

    response = client.get("/tickets", params={"q": "ordainketa", "status": "open"})

    assert response.status_code == 200
    assert [t["title"] for t in response.json()] == ["Ordainketa ez da egiten"]


def test_bilaketa_priority_iragazkiarekin_konbinatzen_da(client):
    client.post(
        "/tickets", json={"title": "Ordainketa ez da egiten", "priority": "high"}
    )
    client.post(
        "/tickets", json={"title": "Ordainketa atzeratua", "priority": "low"}
    )
    client.post("/tickets", json={"title": "Saioa hasteko errorea", "priority": "high"})

    response = client.get("/tickets", params={"q": "ordainketa", "priority": "high"})

    assert response.status_code == 200
    assert [t["title"] for t in response.json()] == ["Ordainketa ez da egiten"]


def test_bilaketa_portzentua_literala_da(client):
    client.post("/tickets", json={"title": "Ataza 100% eginda"})
    client.post("/tickets", json={"title": "Ataza 100X eginda"})

    response = client.get("/tickets", params={"q": "100%"})

    assert response.status_code == 200
    assert [t["title"] for t in response.json()] == ["Ataza 100% eginda"]


def test_bilaketa_azpimarra_literala_da(client):
    client.post("/tickets", json={"title": "ticket_a errebisatu"})
    client.post("/tickets", json={"title": "ticketXa errebisatu"})

    response = client.get("/tickets", params={"q": "ticket_a"})

    assert response.status_code == 200
    assert [t["title"] for t in response.json()] == ["ticket_a errebisatu"]


def test_bilaketa_assignee_eremuan_ez_du_bilatzen(client):
    client.post(
        "/tickets",
        json={"title": "Saioa hasteko errorea", "assignee": "ordainketa"},
    )

    response = client.get("/tickets", params={"q": "ordainketa"})

    assert response.status_code == 200
    assert response.json() == []


def test_bilaketa_ordenaz_id_goranzkoa(client):
    client.post("/tickets", json={"title": "Alfa ordainketa"})
    client.post("/tickets", json={"title": "Beta saioa"})
    client.post("/tickets", json={"title": "Gamma ordainketa"})
    client.post("/tickets", json={"title": "Delta errorea"})
    client.post("/tickets", json={"title": "Epsilon ordainketa"})

    response = client.get("/tickets", params={"q": "ordainketa"})

    assert response.status_code == 200
    assert [t["id"] for t in response.json()] == [1, 3, 5]
