"""
Configuración de la base de datos y dependencias
"""
import os
from functools import lru_cache
from pydantic_settings import BaseSettings

class Settings(BaseSettings):
    database_url: str = "sqlite:///./salud_escolar.db"
    secret_key: str = "tu_clave_secreta_muy_segura_cambiarla_en_produccion"
    algorithm: str = "HS256"
    access_token_expire_minutes: int = 30
    school_name: str = "Colegio Fray Luis de León"
    school_code: str = "FLL001"
    debug: bool = True
    api_v1_str: str = "/api/v1"

    class Config:
        env_file = ".env"

@lru_cache()
def get_settings():
    return Settings()