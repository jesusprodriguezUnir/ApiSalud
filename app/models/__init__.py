"""
Inicialización de modelos
"""
from app.models.base import TimestampMixin
from app.models.alumno import Alumno, FichaSalud
from app.models.intervencion import IntervencionSanitaria
from app.models.medicacion import PlanMedicacion, RegistroToma
from app.models.documento import Documento, ConsentimientoRGPD
from app.models.mensaje import Mensaje

__all__ = [
    "TimestampMixin",
    "Alumno",
    "FichaSalud", 
    "IntervencionSanitaria",
    "PlanMedicacion",
    "RegistroToma",
    "Documento",
    "ConsentimientoRGPD",
    "Mensaje"
]