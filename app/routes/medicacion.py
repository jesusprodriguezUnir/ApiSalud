"""
Rutas para gestión de medicación
"""
from typing import List, Optional
from datetime import datetime, date
from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from app.database import get_db
from app.models.medicacion import PlanMedicacion, RegistroToma
from app.models.alumno import Alumno
from app.schemas.medicacion import (
    PlanMedicacionCreate,
    PlanMedicacionUpdate,
    PlanMedicacionInDB,
    RegistroTomaCreate,
    RegistroTomaUpdate,
    RegistroTomaInDB
)

router = APIRouter(prefix="/medicacion", tags=["medicacion"])


# Rutas para Planes de Medicación
@router.post("/planes", response_model=PlanMedicacionInDB, status_code=status.HTTP_201_CREATED)
async def crear_plan_medicacion(
    plan: PlanMedicacionCreate,
    db: Session = Depends(get_db)
):
    """Crear un nuevo plan de medicación"""
    # Verificar que el alumno existe
    db_alumno = db.query(Alumno).filter(Alumno.id == plan.alumno_id).first()
    if not db_alumno:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Alumno no encontrado"
        )
    
    db_plan = PlanMedicacion(**plan.model_dump())
    db.add(db_plan)
    db.commit()
    db.refresh(db_plan)
    return db_plan


@router.get("/planes", response_model=List[PlanMedicacionInDB])
async def listar_planes_medicacion(
    skip: int = 0,
    limit: int = 100,
    alumno_id: Optional[int] = None,
    activo: Optional[bool] = None,
    requiere_autorizacion: Optional[bool] = None,
    db: Session = Depends(get_db)
):
    """Listar planes de medicación con filtros opcionales"""
    query = db.query(PlanMedicacion)
    
    if alumno_id:
        query = query.filter(PlanMedicacion.alumno_id == alumno_id)
    
    if activo is not None:
        query = query.filter(PlanMedicacion.activo == activo)
    
    if requiere_autorizacion is not None:
        query = query.filter(PlanMedicacion.requiere_autorizacion_padres == requiere_autorizacion)
    
    planes = query.offset(skip).limit(limit).all()
    return planes


@router.get("/planes/{plan_id}", response_model=PlanMedicacionInDB)
async def obtener_plan_medicacion(plan_id: int, db: Session = Depends(get_db)):
    """Obtener un plan de medicación por ID"""
    db_plan = db.query(PlanMedicacion).filter(PlanMedicacion.id == plan_id).first()
    
    if not db_plan:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Plan de medicación no encontrado"
        )
    
    return db_plan


@router.put("/planes/{plan_id}", response_model=PlanMedicacionInDB)
async def actualizar_plan_medicacion(
    plan_id: int,
    plan_update: PlanMedicacionUpdate,
    db: Session = Depends(get_db)
):
    """Actualizar un plan de medicación"""
    db_plan = db.query(PlanMedicacion).filter(PlanMedicacion.id == plan_id).first()
    
    if not db_plan:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Plan de medicación no encontrado"
        )
    
    update_data = plan_update.model_dump(exclude_unset=True)
    
    for field, value in update_data.items():
        setattr(db_plan, field, value)
    
    db.commit()
    db.refresh(db_plan)
    return db_plan


@router.patch("/planes/{plan_id}/autorizar")
async def autorizar_plan_medicacion(
    plan_id: int,
    tutor_nombre: str,
    db: Session = Depends(get_db)
):
    """Autorizar un plan de medicación por parte de los padres/tutores"""
    db_plan = db.query(PlanMedicacion).filter(PlanMedicacion.id == plan_id).first()
    
    if not db_plan:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Plan de medicación no encontrado"
        )
    
    db_plan.autorizacion_recibida = True
    db_plan.fecha_autorizacion = datetime.utcnow()
    db.commit()
    
    return {"message": f"Plan de medicación autorizado por {tutor_nombre}"}


# Rutas para Registros de Tomas
@router.post("/tomas", response_model=RegistroTomaInDB, status_code=status.HTTP_201_CREATED)
async def crear_registro_toma(
    toma: RegistroTomaCreate,
    db: Session = Depends(get_db)
):
    """Crear un nuevo registro de toma"""
    # Verificar que el plan de medicación existe
    db_plan = db.query(PlanMedicacion).filter(PlanMedicacion.id == toma.plan_medicacion_id).first()
    if not db_plan:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Plan de medicación no encontrado"
        )
    
    db_toma = RegistroToma(**toma.model_dump())
    db.add(db_toma)
    db.commit()
    db.refresh(db_toma)
    return db_toma


@router.get("/tomas", response_model=List[RegistroTomaInDB])
async def listar_registros_tomas(
    skip: int = 0,
    limit: int = 100,
    plan_medicacion_id: Optional[int] = None,
    administrada: Optional[bool] = None,
    fecha_inicio: Optional[date] = None,
    fecha_fin: Optional[date] = None,
    db: Session = Depends(get_db)
):
    """Listar registros de tomas con filtros opcionales"""
    query = db.query(RegistroToma)
    
    if plan_medicacion_id:
        query = query.filter(RegistroToma.plan_medicacion_id == plan_medicacion_id)
    
    if administrada is not None:
        query = query.filter(RegistroToma.administrada == administrada)
    
    if fecha_inicio:
        query = query.filter(RegistroToma.fecha_hora_programada >= fecha_inicio)
    
    if fecha_fin:
        query = query.filter(RegistroToma.fecha_hora_programada <= fecha_fin)
    
    query = query.order_by(RegistroToma.fecha_hora_programada.desc())
    tomas = query.offset(skip).limit(limit).all()
    return tomas


@router.put("/tomas/{toma_id}", response_model=RegistroTomaInDB)
async def actualizar_registro_toma(
    toma_id: int,
    toma_update: RegistroTomaUpdate,
    db: Session = Depends(get_db)
):
    """Actualizar un registro de toma (marcar como administrada, etc.)"""
    db_toma = db.query(RegistroToma).filter(RegistroToma.id == toma_id).first()
    
    if not db_toma:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Registro de toma no encontrado"
        )
    
    update_data = toma_update.model_dump(exclude_unset=True)
    
    # Si se marca como administrada, registrar la fecha/hora actual
    if update_data.get("administrada") and not db_toma.administrada:
        update_data["fecha_hora_administrada"] = datetime.utcnow()
    
    for field, value in update_data.items():
        setattr(db_toma, field, value)
    
    db.commit()
    db.refresh(db_toma)
    return db_toma


@router.get("/planes/{plan_id}/tomas", response_model=List[RegistroTomaInDB])
async def listar_tomas_plan(
    plan_id: int,
    skip: int = 0,
    limit: int = 50,
    db: Session = Depends(get_db)
):
    """Obtener todos los registros de tomas de un plan específico"""
    # Verificar que el plan existe
    db_plan = db.query(PlanMedicacion).filter(PlanMedicacion.id == plan_id).first()
    if not db_plan:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Plan de medicación no encontrado"
        )
    
    tomas = db.query(RegistroToma).filter(
        RegistroToma.plan_medicacion_id == plan_id
    ).order_by(
        RegistroToma.fecha_hora_programada.desc()
    ).offset(skip).limit(limit).all()
    
    return tomas