import uuid
from datetime import datetime

from pydantic import BaseModel, ConfigDict, Field


class TicketCrear(BaseModel):
    """Lo que carga el agente. Los campos del sistema no existen acá (D4, R7)."""

    model_config = ConfigDict(str_strip_whitespace=True, extra="ignore")

    cliente_nombre: str = Field(min_length=1)
    cliente_email: str = Field(min_length=1)
    categoria: str = Field(min_length=1)
    prioridad: str = Field(min_length=1)
    descripcion: str = Field(min_length=1)


class TicketLeer(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: uuid.UUID
    cliente_nombre: str
    cliente_email: str
    categoria: str
    prioridad: str
    descripcion: str
    estado: str
    nivel: int
    creado_en: datetime
