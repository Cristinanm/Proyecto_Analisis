from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from Proyecto_Analisis.BackendRegistroMultas.App.Routers import vehiculo_router
from Proyecto_Analisis.BackendRegistroMultas.App.database import Base, engine
from Proyecto_Analisis.BackendRegistroMultas.App.Routers import multa_router

Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="API Sistema de Multas",
    description="Servicio backend para gestión de vehículos y multas",
    version="1.0.0"
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "http://localhost:5173",
        "http://127.0.0.1:5173"
    ],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(vehiculo_router.router, prefix="/api")
app.include_router(multa_router.router, prefix="/api")

@app.get("/")
def root():
    return {
        "success": True,
        "message": "Bienvenido a la API del sistema de multas"
    }

@app.get("/health")
def health_check():
    return {
        "status": "ok"
    }