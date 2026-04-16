from sqlalchemy.orm import Session
from fastapi import HTTPException, status
from App.models.vehiculo_model import Vehiculo
from App.models.multa_model import Multa
from App.schemas.multa_schema import MultaCreate

def buscar_vehiculo_por_placa(db: Session, placa: str):
    return db.query(Vehiculo).filter(Vehiculo.placa == placa).first()

def registrar_multa(db: Session, multa_data: MultaCreate):
    vehiculo = buscar_vehiculo_por_placa(db, multa_data.placa)

    if not vehiculo:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"No se encontró un vehículo con la placa '{multa_data.placa}'"
        )

    nueva_multa = Multa(
        vehiculo_id=vehiculo.id,
        fecha=multa_data.fecha,
        tipo_infraccion=multa_data.tipo_infraccion,
        descripcion=multa_data.descripcion,
        monto_base=multa_data.monto_base,
        estado="pendiente"
    )

    db.add(nueva_multa)
    db.commit()
    db.refresh(nueva_multa)

    return nueva_multa