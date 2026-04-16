from datetime import date
from decimal import Decimal
from sqlalchemy import String, Date, ForeignKey, Numeric, Text
from sqlalchemy.orm import Mapped, mapped_column, relationship
from Proyecto_Analisis.BackendRegistroMultas.App.database import Base

class Multa(Base):
    __tablename__ = "multa"

    id: Mapped[int] = mapped_column(primary_key=True, index=True)
    vehiculo_id: Mapped[int] = mapped_column(ForeignKey("vehiculo.id"), nullable=False)
    fecha: Mapped[date] = mapped_column(Date, nullable=False)
    tipo_infraccion: Mapped[str] = mapped_column(String(100), nullable=False)
    descripcion: Mapped[str] = mapped_column(Text, nullable=False)
    monto_base: Mapped[Decimal] = mapped_column(Numeric(10, 2), nullable=False)
    estado: Mapped[str] = mapped_column(String(20), nullable=False, default="pendiente")

    vehiculo = relationship("Vehiculo", back_populates="multas")