from fastapi import APIRouter, Depends, status
from sqlalchemy.orm import Session
from Proyecto_Analisis.BackendRegistroMultas.App.database import get_db
from Proyecto_Analisis.BackendRegistroMultas.App.schemas.multa_schema import MultaCreate
from Proyecto_Analisis.BackendRegistroMultas.App.Services.multa_service import registrar_multa

router = APIRouter(prefix="/multas", tags=["Multas"])

@router.post("", status_code=status.HTTP_201_CREATED)
def crear_multa(multa_data: MultaCreate, db: Session = Depends(get_db)):
    multa = registrar_multa(db, multa_data)

    return {
        "id": multa.id,
        "vehiculo_id": multa.vehiculo_id,
        "fecha": multa.fecha,
        "tipo_infraccion": multa.tipo_infraccion,
        "descripcion": multa.descripcion,
        "monto_base": float(multa.monto_base),
        "estado": multa.estado,
        "mensaje": "Multa registrada exitosamente"
    }