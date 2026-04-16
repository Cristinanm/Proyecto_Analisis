from pydantic import BaseModel, ConfigDict

class VehiculoResponse(BaseModel):
    id: int
    placa: str
    marca: str
    modelo: str
    anio: int
    propietario: str | None = None

    model_config = ConfigDict(from_attributes=True)