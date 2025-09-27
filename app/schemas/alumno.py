"""
Esquemas Pydantic para Alumnos
"""
from datetime import date, datetime
from typing import Optional
from pydantic import BaseModel, Field, ConfigDict


# Esquemas base para Alumno
class AlumnoBase(BaseModel):
    numero_expediente: str = Field(..., min_length=1, max_length=20)
    nombre: str = Field(..., min_length=1, max_length=100)
    apellidos: str = Field(..., min_length=1, max_length=200)
    fecha_nacimiento: date
    curso: str = Field(..., min_length=1, max_length=20)
    grupo: str = Field(..., min_length=1, max_length=10)
    genero: Optional[str] = Field(None, max_length=10)
    telefono_emergencia: Optional[str] = Field(None, max_length=20)
    contacto_emergencia_nombre: Optional[str] = Field(None, max_length=100)
    contacto_emergencia_relacion: Optional[str] = Field(None, max_length=50)
    observaciones_generales: Optional[str] = None


class AlumnoCreate(AlumnoBase):
    pass


class AlumnoUpdate(BaseModel):
    numero_expediente: Optional[str] = Field(None, min_length=1, max_length=20)
    nombre: Optional[str] = Field(None, min_length=1, max_length=100)
    apellidos: Optional[str] = Field(None, min_length=1, max_length=200)
    fecha_nacimiento: Optional[date] = None
    curso: Optional[str] = Field(None, min_length=1, max_length=20)
    grupo: Optional[str] = Field(None, min_length=1, max_length=10)
    genero: Optional[str] = Field(None, max_length=10)
    telefono_emergencia: Optional[str] = Field(None, max_length=20)
    contacto_emergencia_nombre: Optional[str] = Field(None, max_length=100)
    contacto_emergencia_relacion: Optional[str] = Field(None, max_length=50)
    activo: Optional[bool] = None
    observaciones_generales: Optional[str] = None


class AlumnoInDB(AlumnoBase):
    id: int
    activo: bool
    created_at: datetime
    updated_at: datetime
    
    model_config = ConfigDict(from_attributes=True)


# Esquemas para Ficha de Salud
class FichaSaludBase(BaseModel):
    grupo_sanguineo: Optional[str] = Field(None, max_length=10)
    antecedentes_medicos: Optional[str] = None
    alergias: Optional[str] = None
    medicamentos_cronicos: Optional[str] = None
    observaciones_medicas: Optional[str] = None
    fecha_ultima_revision: Optional[date] = None


class FichaSaludCreate(FichaSaludBase):
    alumno_id: int


class FichaSaludUpdate(FichaSaludBase):
    pass


class FichaSaludInDB(FichaSaludBase):
    id: int
    alumno_id: int
    created_at: datetime
    updated_at: datetime
    
    model_config = ConfigDict(from_attributes=True)


# Esquema completo del alumno con ficha de salud
class AlumnoCompleto(AlumnoInDB):
    ficha_salud: Optional[FichaSaludInDB] = None