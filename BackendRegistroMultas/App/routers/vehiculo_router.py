from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from App.database import get_db
from App.models.vehiculo_model import Vehiculo
from App.schemas.vehiculo_schema import VehiculoResponse

router = APIRouter(prefix="/vehiculos", tags=["Vehiculos"])

@router.get("/placa/{placa}", response_model=VehiculoResponse)
def obtener_vehiculo_por_placa(placa: str, db: Session = Depends(get_db)):
    vehiculo = db.query(Vehiculo).filter(Vehiculo.placa == placa).first()

    if not vehiculo:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"No se encontró un vehículo con la placa '{placa}'"
        )

    return vehiculo