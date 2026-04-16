from sqlalchemy import String, Integer
from sqlalchemy.orm import Mapped, mapped_column, relationship
from Proyecto_Analisis.BackendRegistroMultas.App.database import Base

class Vehiculo(Base):
    __tablename__ = "vehiculo"

    id: Mapped[int] = mapped_column(primary_key=True, index=True)
    placa: Mapped[str] = mapped_column(String(20), unique=True, nullable=False, index=True)
    marca: Mapped[str] = mapped_column(String(50), nullable=False)
    modelo: Mapped[str] = mapped_column(String(50), nullable=False)
    anio: Mapped[int] = mapped_column(Integer, nullable=False)
    propietario: Mapped[str | None] = mapped_column(String(100), nullable=True)

    multas = relationship("Multa", back_populates="vehiculo")