"""
Modelos de Documentos y Consentimientos
"""
from datetime import datetime
from sqlalchemy import Column, Integer, String, DateTime, Text, Boolean, ForeignKey, LargeBinary
from sqlalchemy.orm import relationship
from app.database import Base
from app.models.base import TimestampMixin


class Documento(Base, TimestampMixin):
    __tablename__ = "documentos"

    id = Column(Integer, primary_key=True, index=True)
    alumno_id = Column(Integer, ForeignKey("alumnos.id"), nullable=False)
    tipo_documento = Column(String(50), nullable=False)  # receta, informe, consentimiento, etc.
    nombre_archivo = Column(String(255), nullable=False)
    descripcion = Column(Text)
    fecha_documento = Column(DateTime, default=datetime.utcnow)
    archivo_contenido = Column(LargeBinary)  # Para archivos pequeños
    ruta_archivo = Column(String(500))  # Para archivos en disco
    tamaño_archivo = Column(Integer)
    tipo_mime = Column(String(100))
    confidencial = Column(Boolean, default=True)
    requiere_consentimiento_rgpd = Column(Boolean, default=True)
    consentimiento_rgpd_otorgado = Column(Boolean, default=False)
    fecha_consentimiento = Column(DateTime)
    
    # Relaciones
    alumno = relationship("Alumno", back_populates="documentos")


class ConsentimientoRGPD(Base, TimestampMixin):
    __tablename__ = "consentimientos_rgpd"

    id = Column(Integer, primary_key=True, index=True)
    alumno_id = Column(Integer, ForeignKey("alumnos.id"), nullable=False)
    tipo_consentimiento = Column(String(100), nullable=False)
    descripcion_tratamiento = Column(Text, nullable=False)
    finalidad = Column(String(200), nullable=False)
    legitimacion = Column(String(200), nullable=False)
    consentimiento_otorgado = Column(Boolean, default=False)
    fecha_consentimiento = Column(DateTime)
    tutor_responsable = Column(String(100))
    puede_revocar = Column(Boolean, default=True)
    fecha_revocacion = Column(DateTime)
    activo = Column(Boolean, default=True)