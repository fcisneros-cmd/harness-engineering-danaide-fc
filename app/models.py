import uuid
from datetime import datetime

from sqlalchemy import DateTime, Integer, String, Text
from sqlalchemy.dialects.postgresql import UUID
from sqlalchemy.orm import DeclarativeBase, Mapped, mapped_column


class Base(DeclarativeBase):
    pass


class Ticket(Base):
    __tablename__ = "tickets"

    id: Mapped[uuid.UUID] = mapped_column(UUID(as_uuid=True), primary_key=True)
    cliente_nombre: Mapped[str] = mapped_column(Text)
    cliente_email: Mapped[str] = mapped_column(Text)
    categoria: Mapped[str] = mapped_column(Text)
    prioridad: Mapped[str] = mapped_column(Text)
    descripcion: Mapped[str] = mapped_column(String(2000))
    estado: Mapped[str] = mapped_column(Text)
    nivel: Mapped[int] = mapped_column(Integer)
    creado_en: Mapped[datetime] = mapped_column(DateTime(timezone=True))
