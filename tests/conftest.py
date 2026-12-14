import pytest
from alembic import command
from alembic.config import Config
from fastapi.testclient import TestClient

from app.db import engine
from app.main import app


@pytest.fixture(scope="session", autouse=True)
def base_migrada():
    command.upgrade(Config("alembic.ini"), "head")
    yield


@pytest.fixture
def db_engine():
    return engine


@pytest.fixture
def client():
    return TestClient(app)


@pytest.fixture(autouse=True)
def tabla_vacia():
    from sqlalchemy import text

    with engine.begin() as conn:
        conn.execute(text("TRUNCATE tickets"))
    yield


TICKET_VALIDO = {
    "cliente_nombre": "Ana Prueba",
    "cliente_email": "ana.prueba@example.com",
    "categoria": "Facturación",
    "prioridad": "alta",
    "descripcion": "No puedo descargar la factura de noviembre.",
}
