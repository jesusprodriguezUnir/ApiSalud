"""
Esquemas Pydantic para Intervenciones Sanitarias
"""
from datetime import datetime
from typing import Optional
from pydantic import BaseModel, Field, ConfigDict


class IntervencionSanitariaBase(BaseModel):
    tipo_intervencion: str = Field(..., min_length=1, max_length=50)
    motivo: str = Field(..., min_length=1, max_length=200)
    descripcion: str = Field(..., min_length=1)
    personal_responsable: str = Field(..., min_length=1, max_length=100)
    gravedad: str = Field(default="leve", pattern="^(leve|moderada|grave|critica)$")
    seguimiento_requerido: bool = False
    fecha_seguimiento: Optional[datetime] = None
    observaciones_seguimiento: Optional[str] = None


class IntervencionSanitariaCreate(IntervencionSanitariaBase):
    alumno_id: int
    fecha_hora: Optional[datetime] = None


class IntervencionSanitariaUpdate(BaseModel):
    tipo_intervencion: Optional[str] = Field(None, min_length=1, max_length=50)
    motivo: Optional[str] = Field(None, min_length=1, max_length=200)
    descripcion: Optional[str] = Field(None, min_length=1)
    personal_responsable: Optional[str] = Field(None, min_length=1, max_length=100)
    gravedad: Optional[str] = Field(None, pattern="^(leve|moderada|grave|critica)$")
    seguimiento_requerido: Optional[bool] = None
    fecha_seguimiento: Optional[datetime] = None
    observaciones_seguimiento: Optional[str] = None
    cerrada: Optional[bool] = None


class IntervencionSanitariaInDB(IntervencionSanitariaBase):
    id: int
    alumno_id: int
    fecha_hora: datetime
    cerrada: bool
    created_at: datetime
    updated_at: datetime
    
    model_config = ConfigDict(from_attributes=True)