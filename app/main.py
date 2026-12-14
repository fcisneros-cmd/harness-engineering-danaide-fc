import uuid
from datetime import datetime, timezone

from fastapi import FastAPI, HTTPException, Query
from sqlalchemy import select

from app.db import SessionLocal
from app.models import Ticket
from app.schemas import Estado, Prioridad, TicketCrear, TicketLeer

app = FastAPI(title="Mesa de Ayuda")


@app.get("/salud")
def salud():
    return {"estado": "ok"}


@app.post("/tickets", status_code=201, response_model=TicketLeer)
def crear_ticket(datos: TicketCrear):
    ticket = Ticket(
        id=uuid.uuid4(),
        **datos.model_dump(mode="json"),
        estado="abierto",
        nivel=1,
        creado_en=datetime.now(timezone.utc),
    )
    with SessionLocal() as sesion:
        sesion.add(ticket)
        sesion.commit()
        sesion.refresh(ticket)
        return TicketLeer.model_validate(ticket)


@app.get("/tickets", response_model=list[TicketLeer])
def listar_tickets(
    estado: Estado | None = None,
    prioridad: Prioridad | None = None,
    nivel: int | None = Query(default=None, ge=1, le=3),
):
    consulta = select(Ticket).order_by(Ticket.creado_en.desc(), Ticket.id.asc())
    if estado is not None:
        consulta = consulta.where(Ticket.estado == estado.value)
    if prioridad is not None:
        consulta = consulta.where(Ticket.prioridad == prioridad.value)
    if nivel is not None:
        consulta = consulta.where(Ticket.nivel == nivel)
    with SessionLocal() as sesion:
        return [TicketLeer.model_validate(t) for t in sesion.scalars(consulta)]


@app.get("/tickets/{ticket_id}", response_model=TicketLeer)
def ver_ticket(ticket_id: str):
    try:
        id_ = uuid.UUID(ticket_id)
    except ValueError:
        raise HTTPException(status_code=404, detail="Ticket no encontrado")  # D11
    with SessionLocal() as sesion:
        ticket = sesion.get(Ticket, id_)
        if ticket is None:
            raise HTTPException(status_code=404, detail="Ticket no encontrado")
        return TicketLeer.model_validate(ticket)
