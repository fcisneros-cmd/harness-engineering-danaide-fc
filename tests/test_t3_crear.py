import uuid
from datetime import datetime, timedelta, timezone

from sqlalchemy import text

from tests.conftest import TICKET_VALIDO


def contar_tickets(db_engine):
    with db_engine.connect() as conn:
        return conn.execute(text("SELECT count(*) FROM tickets")).scalar()


def test_r1_crea_ticket_valido_y_lo_devuelve_completo(client, db_engine):
    resp = client.post("/tickets", json=TICKET_VALIDO)

    assert resp.status_code == 201
    cuerpo = resp.json()
    for campo, valor in TICKET_VALIDO.items():
        assert cuerpo[campo] == valor
    assert contar_tickets(db_engine) == 1


def test_r2_asigna_id_unico_estado_abierto_nivel_1_y_fecha(client):
    antes = datetime.now(timezone.utc)

    uno = client.post("/tickets", json=TICKET_VALIDO).json()
    otro = client.post("/tickets", json=TICKET_VALIDO).json()

    uuid.UUID(uno["id"])
    assert uno["id"] != otro["id"]
    assert uno["estado"] == "abierto"
    assert uno["nivel"] == 1
    creado = datetime.fromisoformat(uno["creado_en"])
    assert creado.tzinfo is not None
    assert antes - timedelta(seconds=5) <= creado <= datetime.now(timezone.utc)


def test_r7_ignora_campos_del_sistema(client):
    pedido = {
        **TICKET_VALIDO,
        "id": "00000000-0000-0000-0000-000000000000",
        "estado": "cerrado",
        "nivel": 3,
        "creado_en": "2000-01-01T00:00:00+00:00",
    }

    resp = client.post("/tickets", json=pedido)

    assert resp.status_code == 201
    cuerpo = resp.json()
    assert cuerpo["id"] != pedido["id"]
    assert cuerpo["estado"] == "abierto"
    assert cuerpo["nivel"] == 1
    assert not cuerpo["creado_en"].startswith("2000")


def test_r14_recorta_espacios_de_los_textos(client):
    pedido = {
        **TICKET_VALIDO,
        "cliente_nombre": "  Ana Prueba ",
        "categoria": " Facturación  ",
        "descripcion": "  No puedo descargar la factura.  ",
    }

    cuerpo = client.post("/tickets", json=pedido).json()

    assert cuerpo["cliente_nombre"] == "Ana Prueba"
    assert cuerpo["categoria"] == "Facturación"
    assert cuerpo["descripcion"] == "No puedo descargar la factura."


def test_r14_rechaza_texto_obligatorio_que_queda_vacio(client, db_engine):
    pedido = {**TICKET_VALIDO, "cliente_nombre": "   "}

    resp = client.post("/tickets", json=pedido)

    assert resp.status_code == 422
    assert contar_tickets(db_engine) == 0
