import uuid
from datetime import datetime, timezone

import pytest
from sqlalchemy import text

from tests.conftest import TICKET_VALIDO


def insertar(db_engine, *, creado_en, id_=None, prioridad="alta", estado="abierto", nivel=1):
    id_ = id_ or uuid.uuid4()
    with db_engine.begin() as conn:
        conn.execute(
            text(
                "INSERT INTO tickets (id, cliente_nombre, cliente_email, categoria, prioridad,"
                " descripcion, estado, nivel, creado_en) VALUES (:id, 'Ana Prueba',"
                " 'ana.prueba@example.com', 'Facturación', :prioridad, 'Algo', :estado,"
                " :nivel, :creado_en)"
            ),
            dict(id=id_, prioridad=prioridad, estado=estado, nivel=nivel, creado_en=creado_en),
        )
    return str(id_)


def ids(resp):
    return [t["id"] for t in resp.json()]


def test_r10_lista_todos_del_mas_nuevo_al_mas_viejo(client, db_engine):
    viejo = insertar(db_engine, creado_en=datetime(2026, 1, 1, tzinfo=timezone.utc))
    nuevo = insertar(db_engine, creado_en=datetime(2026, 3, 1, tzinfo=timezone.utc))
    medio = insertar(db_engine, creado_en=datetime(2026, 2, 1, tzinfo=timezone.utc))

    resp = client.get("/tickets")

    assert resp.status_code == 200
    assert ids(resp) == [nuevo, medio, viejo]


def test_r10_desempate_mismo_instante(client, db_engine):
    instante = datetime(2026, 1, 1, tzinfo=timezone.utc)
    b = insertar(db_engine, creado_en=instante, id_=uuid.UUID(int=2))
    a = insertar(db_engine, creado_en=instante, id_=uuid.UUID(int=1))

    assert ids(client.get("/tickets")) == [a, b]


def test_r10_sin_tickets_devuelve_lista_vacia(client):
    resp = client.get("/tickets")

    assert resp.status_code == 200
    assert resp.json() == []


def test_r11_filtra_por_prioridad(client, db_engine):
    t = datetime(2026, 1, 1, tzinfo=timezone.utc)
    alta = insertar(db_engine, creado_en=t, prioridad="alta")
    insertar(db_engine, creado_en=t, prioridad="baja")

    assert ids(client.get("/tickets", params={"prioridad": "alta"})) == [alta]


def test_r11_filtra_por_estado(client, db_engine):
    t = datetime(2026, 1, 1, tzinfo=timezone.utc)
    cerrado = insertar(db_engine, creado_en=t, estado="cerrado")
    insertar(db_engine, creado_en=t, estado="abierto")

    assert ids(client.get("/tickets", params={"estado": "cerrado"})) == [cerrado]


def test_r11_filtra_por_nivel(client, db_engine):
    t = datetime(2026, 1, 1, tzinfo=timezone.utc)
    n2 = insertar(db_engine, creado_en=t, nivel=2)
    insertar(db_engine, creado_en=t, nivel=1)

    assert ids(client.get("/tickets", params={"nivel": 2})) == [n2]


def test_r11_combina_filtros(client, db_engine):
    t = datetime(2026, 1, 1, tzinfo=timezone.utc)
    justo = insertar(db_engine, creado_en=t, prioridad="alta", nivel=2)
    insertar(db_engine, creado_en=t, prioridad="alta", nivel=1)
    insertar(db_engine, creado_en=t, prioridad="baja", nivel=2)

    resp = client.get("/tickets", params={"prioridad": "alta", "nivel": 2})

    assert ids(resp) == [justo]


def test_r11_sin_coincidencias_devuelve_lista_vacia(client, db_engine):
    insertar(db_engine, creado_en=datetime(2026, 1, 1, tzinfo=timezone.utc), prioridad="alta")

    resp = client.get("/tickets", params={"prioridad": "baja"})

    assert resp.status_code == 200
    assert resp.json() == []


@pytest.mark.parametrize(
    "params",
    [{"prioridad": "altisima"}, {"estado": "perdido"}, {"nivel": 4}, {"nivel": "uno"}],
    ids=["prioridad", "estado", "nivel-4", "nivel-texto"],
)
def test_r12_rechaza_filtro_con_valor_no_permitido(client, params):
    resp = client.get("/tickets", params=params)

    assert resp.status_code == 422


def test_r11_el_listado_trae_los_datos_completos(client):
    creado = client.post("/tickets", json=TICKET_VALIDO).json()

    assert client.get("/tickets").json() == [creado]
