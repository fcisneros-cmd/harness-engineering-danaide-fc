import pytest
from sqlalchemy import text

from tests.conftest import TICKET_VALIDO


def contar_tickets(db_engine):
    with db_engine.connect() as conn:
        return conn.execute(text("SELECT count(*) FROM tickets")).scalar()


@pytest.mark.parametrize(
    "campo", ["cliente_nombre", "cliente_email", "categoria", "prioridad", "descripcion"]
)
def test_r3_rechaza_si_falta_un_campo_obligatorio(client, db_engine, campo):
    pedido = {k: v for k, v in TICKET_VALIDO.items() if k != campo}

    resp = client.post("/tickets", json=pedido)

    assert resp.status_code == 422
    assert contar_tickets(db_engine) == 0


@pytest.mark.parametrize("prioridad", ["altisima", "urgente", "", "1"])
def test_r4_rechaza_prioridad_invalida(client, db_engine, prioridad):
    resp = client.post("/tickets", json={**TICKET_VALIDO, "prioridad": prioridad})

    assert resp.status_code == 422
    assert contar_tickets(db_engine) == 0


@pytest.mark.parametrize("prioridad", ["critica", "alta", "media", "baja"])
def test_r4_acepta_las_cuatro_prioridades(client, prioridad):
    resp = client.post("/tickets", json={**TICKET_VALIDO, "prioridad": prioridad})

    assert resp.status_code == 201
    assert resp.json()["prioridad"] == prioridad


def test_r4_normaliza_mayusculas(client):
    resp = client.post("/tickets", json={**TICKET_VALIDO, "prioridad": "Alta"})

    assert resp.status_code == 201
    assert resp.json()["prioridad"] == "alta"


@pytest.mark.parametrize("email", ["ana", "ana@", "@example.com", "ana prueba@example.com"])
def test_r5_rechaza_email_sin_formato(client, db_engine, email):
    resp = client.post("/tickets", json={**TICKET_VALIDO, "cliente_email": email})

    assert resp.status_code == 422
    assert contar_tickets(db_engine) == 0


@pytest.mark.parametrize("descripcion", ["", "x" * 2001], ids=["vacia", "2001"])
def test_r6_rechaza_descripcion_vacia_o_larga(client, db_engine, descripcion):
    resp = client.post("/tickets", json={**TICKET_VALIDO, "descripcion": descripcion})

    assert resp.status_code == 422
    assert contar_tickets(db_engine) == 0


def test_r6_acepta_descripcion_de_2000_caracteres(client):
    resp = client.post("/tickets", json={**TICKET_VALIDO, "descripcion": "x" * 2000})

    assert resp.status_code == 201
