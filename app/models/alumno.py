"""
Modelo de Alumno
"""
from datetime import date
from sqlalchemy import Column, Integer, String, Date, Text, Boolean, ForeignKey
from sqlalchemy.orm import relationship
from app.database import Base
from app.models.base import TimestampMixin


class Alumno(Base, TimestampMixin):
    __tablename__ = "alumnos"

    id = Column(Integer, primary_key=True, index=True)
    numero_expediente = Column(String(20), unique=True, index=True, nullable=False)
    nombre = Column(String(100), nullable=False)
    apellidos = Column(String(200), nullable=False)
    fecha_nacimiento = Column(Date, nullable=False)
    curso = Column(String(20), nullable=False)
    grupo = Column(String(10), nullable=False)
    genero = Column(String(10))
    telefono_emergencia = Column(String(20))
    contacto_emergencia_nombre = Column(String(100))
    contacto_emergencia_relacion = Column(String(50))
    activo = Column(Boolean, default=True)
    observaciones_generales = Column(Text)
    
    # Relaciones
    ficha_salud = relationship("FichaSalud", back_populates="alumno", uselist=False)
    intervenciones = relationship("IntervencionSanitaria", back_populates="alumno")
    medicaciones = relationship("PlanMedicacion", back_populates="alumno")
    documentos = relationship("Documento", back_populates="alumno")
    mensajes_recibidos = relationship("Mensaje", foreign_keys="Mensaje.alumno_id", back_populates="alumno")


class FichaSalud(Base, TimestampMixin):
    __tablename__ = "fichas_salud"

    id = Column(Integer, primary_key=True, index=True)
    alumno_id = Column(Integer, ForeignKey("alumnos.id"), nullable=False, unique=True)
    grupo_sanguineo = Column(String(10))
    antecedentes_medicos = Column(Text)
    alergias = Column(Text)
    medicamentos_cronicos = Column(Text)
    observaciones_medicas = Column(Text)
    fecha_ultima_revision = Column(Date)
    
    # Relaciones
    alumno = relationship("Alumno", back_populates="ficha_salud")