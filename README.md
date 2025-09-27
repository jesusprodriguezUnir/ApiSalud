# API Salud Escolar - Colegio Fray Luis de León

API REST desarrollada con FastAPI para la gestión integral de datos de salud escolar, cumpliendo con las normativas RGPD.

## 🏥 Características Principales

- **Gestión de Alumnos**: Registro completo con fichas de salud, antecedentes médicos y alergias
- **Intervenciones Sanitarias**: Registro de visitas a enfermería y primeros auxilios
- **Medicación**: Control de planes de medicación, tomas y autorizaciones parentales
- **Documentos**: Gestión de recetas, informes médicos y consentimientos RGPD
- **Comunicación**: Mensajería segura entre personal sanitario y padres/tutores
- **Cumplimiento RGPD**: Gestión de consentimientos y protección de datos

## 🚀 Instalación y Configuración

### Prerrequisitos

- Python 3.11+
- pip

### Instalación Local

1. **Clonar el repositorio**
```bash
git clone <url-repositorio>
cd ApiSalud
```

2. **Crear entorno virtual**
```bash
python -m venv venv
venv\Scripts\activate  # Windows
# source venv/bin/activate  # Linux/Mac
```

3. **Instalar dependencias**
```bash
pip install -r requirements.txt
```

4. **Configurar variables de entorno**
```bash
copy .env.example .env
# Editar .env con tu configuración
```

5. **Ejecutar la aplicación**
```bash
uvicorn app.main:app --reload
```

La API estará disponible en: http://localhost:8000

### Instalación con Docker

1. **Construir y ejecutar con Docker Compose**
```bash
docker-compose up --build
```

2. **O construir imagen manualmente**
```bash
docker build -t api-salud .
docker run -p 8000:8000 -v ./data:/app/data api-salud
```

## 📚 Documentación de la API

- **Swagger UI**: http://localhost:8000/api/v1/docs
- **ReDoc**: http://localhost:8000/api/v1/redoc
- **OpenAPI JSON**: http://localhost:8000/api/v1/openapi.json

## 🏗️ Estructura del Proyecto

```
ApiSalud/
├── app/
│   ├── models/          # Modelos SQLAlchemy
│   │   ├── alumno.py
│   │   ├── intervencion.py
│   │   ├── medicacion.py
│   │   ├── documento.py
│   │   ├── mensaje.py
│   │   └── base.py
│   ├── schemas/         # Esquemas Pydantic
│   │   ├── alumno.py
│   │   ├── intervencion.py
│   │   └── medicacion.py
│   ├── routes/          # Rutas de la API
│   │   ├── alumnos.py
│   │   ├── intervenciones.py
│   │   └── medicacion.py
│   ├── services/        # Lógica de negocio
│   ├── config.py        # Configuración
│   ├── database.py      # Configuración BD
│   └── main.py          # Aplicación principal
├── tests/               # Pruebas unitarias
│   ├── test_alumnos.py
│   ├── test_intervenciones.py
│   └── conftest.py
├── requirements.txt     # Dependencias
├── Dockerfile          # Imagen Docker
├── docker-compose.yml  # Orquestación
└── README.md           # Documentación
```

## 🔍 Endpoints Principales

### Alumnos
- `GET /api/v1/alumnos/` - Listar alumnos
- `POST /api/v1/alumnos/` - Crear alumno
- `GET /api/v1/alumnos/{id}` - Obtener alumno
- `PUT /api/v1/alumnos/{id}` - Actualizar alumno
- `POST /api/v1/alumnos/{id}/ficha-salud` - Crear ficha de salud

### Intervenciones Sanitarias
- `GET /api/v1/intervenciones/` - Listar intervenciones
- `POST /api/v1/intervenciones/` - Crear intervención
- `GET /api/v1/intervenciones/{id}` - Obtener intervención
- `PUT /api/v1/intervenciones/{id}` - Actualizar intervención
- `PATCH /api/v1/intervenciones/{id}/cerrar` - Cerrar intervención

### Medicación
- `GET /api/v1/medicacion/planes` - Listar planes de medicación
- `POST /api/v1/medicacion/planes` - Crear plan de medicación
- `PATCH /api/v1/medicacion/planes/{id}/autorizar` - Autorizar plan
- `GET /api/v1/medicacion/tomas` - Listar registros de tomas
- `POST /api/v1/medicacion/tomas` - Registrar toma

## 🧪 Pruebas

```bash
# Ejecutar todas las pruebas
pytest

# Ejecutar con cobertura
pytest --cov=app

# Ejecutar pruebas específicas
pytest tests/test_alumnos.py -v
```

## 🔒 Seguridad y RGPD

### Principios Implementados

1. **Minimización de Datos**: Solo se recopilan datos necesarios
2. **Consentimiento Explícito**: Sistema de consentimientos RGPD
3. **Derecho al Olvido**: Capacidad de eliminar datos personales
4. **Cifrado**: Datos sensibles cifrados en reposo
5. **Auditoría**: Registro de todas las operaciones

### Configuración de Seguridad

```env
# Cambiar en producción
SECRET_KEY=tu_clave_secreta_muy_segura
ALGORITHM=HS256
ACCESS_TOKEN_EXPIRE_MINUTES=30
```

## 📝 Modelos de Datos

### Alumno
- Información personal básica
- Datos de contacto de emergencia
- Relación con ficha de salud

### Ficha de Salud
- Grupo sanguíneo
- Antecedentes médicos
- Alergias conocidas
- Medicación crónica

### Intervención Sanitaria
- Tipo de intervención
- Descripción detallada
- Gravedad y seguimiento
- Personal responsable

### Plan de Medicación
- Medicamento y dosis
- Horarios de administración
- Autorización parental
- Registro de tomas

## 🚀 Despliegue en Producción

### Consideraciones Importantes

1. **Base de Datos**: Cambiar a PostgreSQL o MySQL
2. **Secrets**: Usar gestores de secretos
3. **HTTPS**: Configurar certificados SSL
4. **Logs**: Implementar logging estructurado
5. **Monitoring**: Configurar métricas y alertas

### Variables de Entorno para Producción

```env
DATABASE_URL=postgresql://user:pass@localhost/salud_db
SECRET_KEY=clave_super_secreta_production
DEBUG=False
ALLOWED_HOSTS=tu-dominio.com
```

## 🤝 Contribuir

1. Fork del proyecto
2. Crear rama feature (`git checkout -b feature/nueva-funcionalidad`)
3. Commit cambios (`git commit -am 'Añadir nueva funcionalidad'`)
4. Push a la rama (`git push origin feature/nueva-funcionalidad`)
5. Crear Pull Request

## 📄 Licencia

Este proyecto está bajo la Licencia MIT - ver archivo [LICENSE](LICENSE) para detalles.

## 📞 Soporte

Para soporte y consultas:
- Email: soporte@colegiofrayluis.edu
- Teléfono: +34 XXX XXX XXX

---

**⚠️ Aviso Legal**: Esta aplicación maneja datos sensibles de salud. Asegúrate de cumplir con todas las regulaciones locales de protección de datos (RGPD, LOPD-GDD) antes del despliegue en producción.