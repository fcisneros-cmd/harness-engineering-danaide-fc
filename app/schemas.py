import uuid
from datetime import datetime
from enum import Enum

from pydantic import BaseModel, ConfigDict, EmailStr, Field, field_validator


class Prioridad(str, Enum):
    critica = "critica"
    alta = "alta"
    media = "media"
    baja = "baja"


class Estado(str, Enum):
    abierto = "abierto"
    cerrado = "cerrado"


class TicketCrear(BaseModel):
    """Lo que carga el agente. Los campos del sistema no existen acá (D4, R7)."""

    model_config = ConfigDict(str_strip_whitespace=True, extra="ignore")

    cliente_nombre: str = Field(min_length=1)
    cliente_email: EmailStr
    categoria: str = Field(min_length=1)
    prioridad: Prioridad
    descripcion: str = Field(min_length=1, max_length=2000)

    @field_validator("prioridad", mode="before")
    @classmethod
    def prioridad_en_minuscula(cls, valor):
        return valor.lower() if isinstance(valor, str) else valor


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
