"""
Modelo de Mensajes para comunicación segura
"""
from datetime import datetime
from sqlalchemy import Column, Integer, String, DateTime, Text, Boolean, ForeignKey
from sqlalchemy.orm import relationship
from app.database import Base
from app.models.base import TimestampMixin


class Mensaje(Base, TimestampMixin):
    __tablename__ = "mensajes"

    id = Column(Integer, primary_key=True, index=True)
    alumno_id = Column(Integer, ForeignKey("alumnos.id"), nullable=False)
    remitente_tipo = Column(String(20), nullable=False)  # personal_sanitario, padre_tutor
    remitente_nombre = Column(String(100), nullable=False)
    remitente_email = Column(String(100))
    destinatario_tipo = Column(String(20), nullable=False)
    destinatario_nombre = Column(String(100), nullable=False)
    destinatario_email = Column(String(100))
    asunto = Column(String(200), nullable=False)
    contenido = Column(Text, nullable=False)
    prioridad = Column(String(20), default="normal")  # baja, normal, alta, urgente
    fecha_envio = Column(DateTime, default=datetime.utcnow)
    leido = Column(Boolean, default=False)
    fecha_lectura = Column(DateTime)
    requiere_respuesta = Column(Boolean, default=False)
    respondido = Column(Boolean, default=False)
    mensaje_padre_id = Column(Integer, ForeignKey("mensajes.id"))  # Para hilos de conversación
    confidencial = Column(Boolean, default=True)
    
    # Relaciones
    alumno = relationship("Alumno", back_populates="mensajes_recibidos")
    respuestas = relationship("Mensaje", backref="mensaje_padre", remote_side=[id])