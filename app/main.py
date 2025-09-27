"""
Aplicación principal FastAPI para gestión de salud escolar
"""
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.config import get_settings
from app.database import engine
from app.models import *
from app.routes import alumnos, intervenciones, medicacion

# Crear las tablas
from app.database import Base
Base.metadata.create_all(bind=engine)

settings = get_settings()

# Crear instancia de FastAPI
app = FastAPI(
    title="API Salud Escolar - Colegio Fray Luis de León",
    description="API REST para gestión de datos de salud escolar siguiendo normativas RGPD",
    version="1.0.0",
    docs_url=f"{settings.api_v1_str}/docs",
    redoc_url=f"{settings.api_v1_str}/redoc",
    openapi_url=f"{settings.api_v1_str}/openapi.json"
)

# Configurar CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # En producción, especificar orígenes permitidos
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Incluir rutas
app.include_router(alumnos.router, prefix=settings.api_v1_str)
app.include_router(intervenciones.router, prefix=settings.api_v1_str)
app.include_router(medicacion.router, prefix=settings.api_v1_str)

@app.get("/")
async def root():
    """Endpoint raíz con información de la API"""
    return {
        "message": f"API Salud Escolar - {settings.school_name}",
        "version": "1.0.0",
        "docs": f"{settings.api_v1_str}/docs",
        "school_code": settings.school_code
    }

@app.get("/health")
async def health_check():
    """Endpoint para verificar el estado de la API"""
    return {"status": "healthy", "message": "API funcionando correctamente"}

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(
        "app.main:app",
        host="0.0.0.0",
        port=8000,
        reload=settings.debug
    )