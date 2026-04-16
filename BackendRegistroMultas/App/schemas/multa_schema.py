from datetime import date
from decimal import Decimal
from pydantic import BaseModel, Field, ConfigDict

class MultaCreate(BaseModel):
    placa: str = Field(..., min_length=1, max_length=20)
    fecha: date
    tipo_infraccion: str = Field(..., min_length=3, max_length=100)
    descripcion: str = Field(..., min_length=5)
    monto_base: Decimal = Field(..., gt=0)

class MultaResponse(BaseModel):
    id: int
    vehiculo_id: int
    fecha: date
    tipo_infraccion: str
    descripcion: str
    monto_base: Decimal
    estado: str
    mensaje: str

class MultaDetalleResponse(BaseModel):
    id: int
    vehiculo_id: int
    fecha: date
    tipo_infraccion: str
    descripcion: str
    monto_base: Decimal
    estado: str

    model_config = ConfigDict(from_attributes=True)