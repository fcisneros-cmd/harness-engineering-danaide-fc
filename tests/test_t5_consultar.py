import uuid

from tests.conftest import TICKET_VALIDO


def test_r8_consulta_ticket_existente_con_los_mismos_datos(client):
    creado = client.post("/tickets", json=TICKET_VALIDO).json()

    resp = client.get(f"/tickets/{creado['id']}")

    assert resp.status_code == 200
    assert resp.json() == creado


def test_r9_id_inexistente_indica_que_no_existe(client):
    resp = client.get(f"/tickets/{uuid.uuid4()}")

    assert resp.status_code == 404
    assert resp.json() == {"detail": "Ticket no encontrado"}


def test_r9_id_mal_formado_indica_que_no_existe(client):
    resp = client.get("/tickets/no-es-un-uuid")

    assert resp.status_code == 404
    assert resp.json() == {"detail": "Ticket no encontrado"}
