"""
Rutas para gestión de alumnos
"""
from typing import List, Optional
from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from app.database import get_db
from app.models.alumno import Alumno, FichaSalud
from app.schemas.alumno import (
    AlumnoCreate, AlumnoUpdate, AlumnoInDB, AlumnoCompleto,
    FichaSaludCreate, FichaSaludUpdate, FichaSaludInDB
)

router = APIRouter(prefix="/alumnos", tags=["alumnos"])


@router.post("/", response_model=AlumnoInDB, status_code=status.HTTP_201_CREATED)
async def crear_alumno(
    alumno: AlumnoCreate,
    db: Session = Depends(get_db)
):
    """Crear un nuevo alumno"""
    # Verificar que no exista otro alumno con el mismo número de expediente
    db_alumno = db.query(Alumno).filter(
        Alumno.numero_expediente == alumno.numero_expediente
    ).first()
    
    if db_alumno:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Ya existe un alumno con este número de expediente"
        )
    
    db_alumno = Alumno(**alumno.model_dump())
    db.add(db_alumno)
    db.commit()
    db.refresh(db_alumno)
    return db_alumno


@router.get("/", response_model=List[AlumnoInDB])
async def listar_alumnos(
    skip: int = 0,
    limit: int = 100,
    activo: Optional[bool] = None,
    curso: Optional[str] = None,
    db: Session = Depends(get_db)
):
    """Listar alumnos con filtros opcionales"""
    query = db.query(Alumno)
    
    if activo is not None:
        query = query.filter(Alumno.activo == activo)
    
    if curso:
        query = query.filter(Alumno.curso == curso)
    
    alumnos = query.offset(skip).limit(limit).all()
    return alumnos


@router.get("/{alumno_id}", response_model=AlumnoCompleto)
async def obtener_alumno(alumno_id: int, db: Session = Depends(get_db)):
    """Obtener un alumno por ID con su ficha de salud"""
    db_alumno = db.query(Alumno).filter(Alumno.id == alumno_id).first()
    
    if not db_alumno:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Alumno no encontrado"
        )
    
    return db_alumno


@router.put("/{alumno_id}", response_model=AlumnoInDB)
async def actualizar_alumno(
    alumno_id: int,
    alumno_update: AlumnoUpdate,
    db: Session = Depends(get_db)
):
    """Actualizar datos de un alumno"""
    db_alumno = db.query(Alumno).filter(Alumno.id == alumno_id).first()
    
    if not db_alumno:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Alumno no encontrado"
        )
    
    update_data = alumno_update.model_dump(exclude_unset=True)
    
    for field, value in update_data.items():
        setattr(db_alumno, field, value)
    
    db.commit()
    db.refresh(db_alumno)
    return db_alumno


@router.delete("/{alumno_id}")
async def eliminar_alumno(alumno_id: int, db: Session = Depends(get_db)):
    """Desactivar un alumno (soft delete)"""
    db_alumno = db.query(Alumno).filter(Alumno.id == alumno_id).first()
    
    if not db_alumno:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Alumno no encontrado"
        )
    
    db_alumno.activo = False
    db.commit()
    return {"message": "Alumno desactivado correctamente"}


# Rutas para Ficha de Salud
@router.post("/{alumno_id}/ficha-salud", response_model=FichaSaludInDB, status_code=status.HTTP_201_CREATED)
async def crear_ficha_salud(
    alumno_id: int,
    ficha: FichaSaludCreate,
    db: Session = Depends(get_db)
):
    """Crear o actualizar la ficha de salud de un alumno"""
    # Verificar que el alumno existe
    db_alumno = db.query(Alumno).filter(Alumno.id == alumno_id).first()
    if not db_alumno:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Alumno no encontrado"
        )
    
    # Verificar si ya existe una ficha de salud
    db_ficha = db.query(FichaSalud).filter(FichaSalud.alumno_id == alumno_id).first()
    
    if db_ficha:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="El alumno ya tiene una ficha de salud. Use PUT para actualizarla."
        )
    
    ficha.alumno_id = alumno_id
    db_ficha = FichaSalud(**ficha.model_dump())
    db.add(db_ficha)
    db.commit()
    db.refresh(db_ficha)
    return db_ficha


@router.put("/{alumno_id}/ficha-salud", response_model=FichaSaludInDB)
async def actualizar_ficha_salud(
    alumno_id: int,
    ficha_update: FichaSaludUpdate,
    db: Session = Depends(get_db)
):
    """Actualizar la ficha de salud de un alumno"""
    db_ficha = db.query(FichaSalud).filter(FichaSalud.alumno_id == alumno_id).first()
    
    if not db_ficha:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Ficha de salud no encontrada"
        )
    
    update_data = ficha_update.model_dump(exclude_unset=True)
    
    for field, value in update_data.items():
        setattr(db_ficha, field, value)
    
    db.commit()
    db.refresh(db_ficha)
    return db_ficha