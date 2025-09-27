"""
Esquemas Pydantic para Medicación
"""
from datetime import datetime
from typing import Optional, List
from pydantic import BaseModel, Field, ConfigDict


class PlanMedicacionBase(BaseModel):
    medicamento: str = Field(..., min_length=1, max_length=200)
    dosis: str = Field(..., min_length=1, max_length=100)
    via_administracion: str = Field(..., min_length=1, max_length=50)
    frecuencia: str = Field(..., min_length=1, max_length=100)
    horarios: Optional[List[str]] = None
    fecha_inicio: datetime
    fecha_fin: Optional[datetime] = None
    medico_prescriptor: Optional[str] = Field(None, max_length=100)
    instrucciones_especiales: Optional[str] = None
    requiere_autorizacion_padres: bool = True


class PlanMedicacionCreate(PlanMedicacionBase):
    alumno_id: int


class PlanMedicacionUpdate(BaseModel):
    medicamento: Optional[str] = Field(None, min_length=1, max_length=200)
    dosis: Optional[str] = Field(None, min_length=1, max_length=100)
    via_administracion: Optional[str] = Field(None, min_length=1, max_length=50)
    frecuencia: Optional[str] = Field(None, min_length=1, max_length=100)
    horarios: Optional[List[str]] = None
    fecha_inicio: Optional[datetime] = None
    fecha_fin: Optional[datetime] = None
    medico_prescriptor: Optional[str] = Field(None, max_length=100)
    instrucciones_especiales: Optional[str] = None
    activo: Optional[bool] = None
    requiere_autorizacion_padres: Optional[bool] = None
    autorizacion_recibida: Optional[bool] = None
    fecha_autorizacion: Optional[datetime] = None


class PlanMedicacionInDB(PlanMedicacionBase):
    id: int
    alumno_id: int
    activo: bool
    autorizacion_recibida: bool
    fecha_autorizacion: Optional[datetime]
    created_at: datetime
    updated_at: datetime
    
    model_config = ConfigDict(from_attributes=True)


# Esquemas para Registro de Tomas
class RegistroTomaBase(BaseModel):
    fecha_hora_programada: datetime
    administrada: bool = False
    personal_administrador: Optional[str] = Field(None, max_length=100)
    observaciones: Optional[str] = None
    motivo_no_administracion: Optional[str] = Field(None, max_length=200)


class RegistroTomaCreate(RegistroTomaBase):
    plan_medicacion_id: int


class RegistroTomaUpdate(BaseModel):
    fecha_hora_administrada: Optional[datetime] = None
    administrada: Optional[bool] = None
    personal_administrador: Optional[str] = Field(None, max_length=100)
    observaciones: Optional[str] = None
    motivo_no_administracion: Optional[str] = Field(None, max_length=200)


class RegistroTomaInDB(RegistroTomaBase):
    id: int
    plan_medicacion_id: int
    fecha_hora_administrada: Optional[datetime]
    created_at: datetime
    updated_at: datetime
    
    model_config = ConfigDict(from_attributes=True)