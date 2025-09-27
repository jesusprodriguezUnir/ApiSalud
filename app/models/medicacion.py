"""
Modelos de Medicación
"""
from datetime import datetime, time
from sqlalchemy import Column, Integer, String, DateTime, Text, Boolean, ForeignKey, Time, JSON
from sqlalchemy.orm import relationship
from app.database import Base
from app.models.base import TimestampMixin


class PlanMedicacion(Base, TimestampMixin):
    __tablename__ = "planes_medicacion"

    id = Column(Integer, primary_key=True, index=True)
    alumno_id = Column(Integer, ForeignKey("alumnos.id"), nullable=False)
    medicamento = Column(String(200), nullable=False)
    dosis = Column(String(100), nullable=False)
    via_administracion = Column(String(50), nullable=False)  # oral, inhalada, topica, etc.
    frecuencia = Column(String(100), nullable=False)  # cada 8h, antes comidas, etc.
    horarios = Column(JSON)  # Lista de horarios específicos
    fecha_inicio = Column(DateTime, nullable=False)
    fecha_fin = Column(DateTime)
    medico_prescriptor = Column(String(100))
    instrucciones_especiales = Column(Text)
    activo = Column(Boolean, default=True)
    requiere_autorizacion_padres = Column(Boolean, default=True)
    autorizacion_recibida = Column(Boolean, default=False)
    fecha_autorizacion = Column(DateTime)
    
    # Relaciones
    alumno = relationship("Alumno", back_populates="medicaciones")
    tomas = relationship("RegistroToma", back_populates="plan_medicacion")


class RegistroToma(Base, TimestampMixin):
    __tablename__ = "registros_tomas"

    id = Column(Integer, primary_key=True, index=True)
    plan_medicacion_id = Column(Integer, ForeignKey("planes_medicacion.id"), nullable=False)
    fecha_hora_programada = Column(DateTime, nullable=False)
    fecha_hora_administrada = Column(DateTime)
    administrada = Column(Boolean, default=False)
    personal_administrador = Column(String(100))
    observaciones = Column(Text)
    motivo_no_administracion = Column(String(200))  # ausencia, rechazo, etc.
    
    # Relaciones
    plan_medicacion = relationship("PlanMedicacion", back_populates="tomas")