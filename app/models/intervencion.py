"""
Modelos de Intervenciones Sanitarias
"""
from datetime import datetime
from sqlalchemy import Column, Integer, String, DateTime, Text, Boolean, ForeignKey
from sqlalchemy.orm import relationship
from app.database import Base
from app.models.base import TimestampMixin


class IntervencionSanitaria(Base, TimestampMixin):
    __tablename__ = "intervenciones_sanitarias"

    id = Column(Integer, primary_key=True, index=True)
    alumno_id = Column(Integer, ForeignKey("alumnos.id"), nullable=False)
    tipo_intervencion = Column(String(50), nullable=False)  # primeros_auxilios, enfermeria, emergencia
    motivo = Column(String(200), nullable=False)
    descripcion = Column(Text, nullable=False)
    fecha_hora = Column(DateTime, default=datetime.utcnow, nullable=False)
    personal_responsable = Column(String(100), nullable=False)
    gravedad = Column(String(20), default="leve")  # leve, moderada, grave, critica
    seguimiento_requerido = Column(Boolean, default=False)
    fecha_seguimiento = Column(DateTime)
    observaciones_seguimiento = Column(Text)
    cerrada = Column(Boolean, default=False)
    
    # Relaciones
    alumno = relationship("Alumno", back_populates="intervenciones")