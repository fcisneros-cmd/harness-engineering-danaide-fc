def test_t1_api_responde_salud(client):
    resp = client.get("/salud")

    assert resp.status_code == 200
    assert resp.json() == {"estado": "ok"}
