from sqlalchemy import inspect


def test_r13_existe_tabla_tickets_con_sus_columnas(db_engine):
    columnas = {c["name"] for c in inspect(db_engine).get_columns("tickets")}

    assert columnas == {
        "id",
        "cliente_nombre",
        "cliente_email",
        "categoria",
        "prioridad",
        "descripcion",
        "estado",
        "nivel",
        "creado_en",
    }
