"""
Rutas para intervenciones sanitarias
"""
from typing import List, Optional
from datetime import datetime, date
from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from app.database import get_db
from app.models.intervencion import IntervencionSanitaria
from app.models.alumno import Alumno
from app.schemas.intervencion import (
    IntervencionSanitariaCreate,
    IntervencionSanitariaUpdate,
    IntervencionSanitariaInDB
)

router = APIRouter(prefix="/intervenciones", tags=["intervenciones"])


@router.post("/", response_model=IntervencionSanitariaInDB, status_code=status.HTTP_201_CREATED)
async def crear_intervencion(
    intervencion: IntervencionSanitariaCreate,
    db: Session = Depends(get_db)
):
    """Crear una nueva intervención sanitaria"""
    # Verificar que el alumno existe
    db_alumno = db.query(Alumno).filter(Alumno.id == intervencion.alumno_id).first()
    if not db_alumno:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Alumno no encontrado"
        )
    
    # Si no se especifica fecha_hora, usar la actual
    if not intervencion.fecha_hora:
        intervencion.fecha_hora = datetime.utcnow()
    
    db_intervencion = IntervencionSanitaria(**intervencion.model_dump())
    db.add(db_intervencion)
    db.commit()
    db.refresh(db_intervencion)
    return db_intervencion


@router.get("/", response_model=List[IntervencionSanitariaInDB])
async def listar_intervenciones(
    skip: int = 0,
    limit: int = 100,
    alumno_id: Optional[int] = None,
    tipo_intervencion: Optional[str] = None,
    gravedad: Optional[str] = None,
    cerrada: Optional[bool] = None,
    fecha_inicio: Optional[date] = None,
    fecha_fin: Optional[date] = None,
    db: Session = Depends(get_db)
):
    """Listar intervenciones con filtros opcionales"""
    query = db.query(IntervencionSanitaria)
    
    if alumno_id:
        query = query.filter(IntervencionSanitaria.alumno_id == alumno_id)
    
    if tipo_intervencion:
        query = query.filter(IntervencionSanitaria.tipo_intervencion == tipo_intervencion)
    
    if gravedad:
        query = query.filter(IntervencionSanitaria.gravedad == gravedad)
    
    if cerrada is not None:
        query = query.filter(IntervencionSanitaria.cerrada == cerrada)
    
    if fecha_inicio:
        query = query.filter(IntervencionSanitaria.fecha_hora >= fecha_inicio)
    
    if fecha_fin:
        query = query.filter(IntervencionSanitaria.fecha_hora <= fecha_fin)
    
    query = query.order_by(IntervencionSanitaria.fecha_hora.desc())
    intervenciones = query.offset(skip).limit(limit).all()
    return intervenciones


@router.get("/{intervencion_id}", response_model=IntervencionSanitariaInDB)
async def obtener_intervencion(intervencion_id: int, db: Session = Depends(get_db)):
    """Obtener una intervención por ID"""
    db_intervencion = db.query(IntervencionSanitaria).filter(
        IntervencionSanitaria.id == intervencion_id
    ).first()
    
    if not db_intervencion:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Intervención no encontrada"
        )
    
    return db_intervencion


@router.put("/{intervencion_id}", response_model=IntervencionSanitariaInDB)
async def actualizar_intervencion(
    intervencion_id: int,
    intervencion_update: IntervencionSanitariaUpdate,
    db: Session = Depends(get_db)
):
    """Actualizar una intervención sanitaria"""
    db_intervencion = db.query(IntervencionSanitaria).filter(
        IntervencionSanitaria.id == intervencion_id
    ).first()
    
    if not db_intervencion:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Intervención no encontrada"
        )
    
    update_data = intervencion_update.model_dump(exclude_unset=True)
    
    for field, value in update_data.items():
        setattr(db_intervencion, field, value)
    
    db.commit()
    db.refresh(db_intervencion)
    return db_intervencion


@router.get("/alumno/{alumno_id}", response_model=List[IntervencionSanitariaInDB])
async def listar_intervenciones_alumno(
    alumno_id: int,
    skip: int = 0,
    limit: int = 50,
    db: Session = Depends(get_db)
):
    """Obtener todas las intervenciones de un alumno específico"""
    # Verificar que el alumno existe
    db_alumno = db.query(Alumno).filter(Alumno.id == alumno_id).first()
    if not db_alumno:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Alumno no encontrado"
        )
    
    intervenciones = db.query(IntervencionSanitaria).filter(
        IntervencionSanitaria.alumno_id == alumno_id
    ).order_by(
        IntervencionSanitaria.fecha_hora.desc()
    ).offset(skip).limit(limit).all()
    
    return intervenciones


@router.patch("/{intervencion_id}/cerrar")
async def cerrar_intervencion(intervencion_id: int, db: Session = Depends(get_db)):
    """Cerrar una intervención sanitaria"""
    db_intervencion = db.query(IntervencionSanitaria).filter(
        IntervencionSanitaria.id == intervencion_id
    ).first()
    
    if not db_intervencion:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Intervención no encontrada"
        )
    
    db_intervencion.cerrada = True
    db.commit()
    return {"message": "Intervención cerrada correctamente"}