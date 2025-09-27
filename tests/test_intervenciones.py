"""
Pruebas para el módulo de intervenciones sanitarias
"""
import pytest
from datetime import datetime
from fastapi.testclient import TestClient


def test_crear_intervencion(client: TestClient):
    """Test para crear una nueva intervención sanitaria"""
    # Primero crear un alumno
    alumno_data = {
        "numero_expediente": "INT001",
        "nombre": "María",
        "apellidos": "Fernández Castro",
        "fecha_nacimiento": "2010-09-12",
        "curso": "6º Primaria",
        "grupo": "A"
    }
    alumno_response = client.post("/api/v1/alumnos/", json=alumno_data)
    alumno = alumno_response.json()
    
    # Crear intervención
    intervencion_data = {
        "alumno_id": alumno["id"],
        "tipo_intervencion": "primeros_auxilios",
        "motivo": "Caída en el patio",
        "descripcion": "El alumno se cayó durante el recreo y presenta rozadura en la rodilla izquierda",
        "personal_responsable": "Enfermera Escolar",
        "gravedad": "leve"
    }
    
    response = client.post("/api/v1/intervenciones/", json=intervencion_data)
    assert response.status_code == 201
    
    data = response.json()
    assert data["alumno_id"] == alumno["id"]
    assert data["tipo_intervencion"] == intervencion_data["tipo_intervencion"]
    assert data["motivo"] == intervencion_data["motivo"]
    assert data["gravedad"] == intervencion_data["gravedad"]
    assert data["cerrada"] is False
    assert "fecha_hora" in data


def test_listar_intervenciones(client: TestClient):
    """Test para listar intervenciones"""
    response = client.get("/api/v1/intervenciones/")
    assert response.status_code == 200
    
    data = response.json()
    assert isinstance(data, list)


def test_obtener_intervencion(client: TestClient):
    """Test para obtener una intervención específica"""
    # Crear alumno e intervención
    alumno_data = {
        "numero_expediente": "INT002",
        "nombre": "David",
        "apellidos": "Torres Blanco",
        "fecha_nacimiento": "2011-04-08",
        "curso": "5º Primaria",
        "grupo": "B"
    }
    alumno_response = client.post("/api/v1/alumnos/", json=alumno_data)
    alumno = alumno_response.json()
    
    intervencion_data = {
        "alumno_id": alumno["id"],
        "tipo_intervencion": "enfermeria",
        "motivo": "Dolor de cabeza",
        "descripcion": "El alumno refiere dolor de cabeza leve",
        "personal_responsable": "Auxiliar de Enfermería",
        "gravedad": "leve"
    }
    create_response = client.post("/api/v1/intervenciones/", json=intervencion_data)
    created_intervencion = create_response.json()
    
    # Obtener intervención
    response = client.get(f"/api/v1/intervenciones/{created_intervencion['id']}")
    assert response.status_code == 200
    
    data = response.json()
    assert data["id"] == created_intervencion["id"]
    assert data["motivo"] == intervencion_data["motivo"]


def test_actualizar_intervencion(client: TestClient):
    """Test para actualizar una intervención"""
    # Crear alumno e intervención
    alumno_data = {
        "numero_expediente": "INT003",
        "nombre": "Sandra",
        "apellidos": "Moreno Jiménez",
        "fecha_nacimiento": "2009-11-30",
        "curso": "1º ESO",
        "grupo": "A"
    }
    alumno_response = client.post("/api/v1/alumnos/", json=alumno_data)
    alumno = alumno_response.json()
    
    intervencion_data = {
        "alumno_id": alumno["id"],
        "tipo_intervencion": "primeros_auxilios",
        "motivo": "Corte en el dedo",
        "descripcion": "Corte superficial en el dedo índice",
        "personal_responsable": "Enfermera",
        "gravedad": "leve"
    }
    create_response = client.post("/api/v1/intervenciones/", json=intervencion_data)
    created_intervencion = create_response.json()
    
    # Actualizar intervención
    update_data = {
        "seguimiento_requerido": True,
        "observaciones_seguimiento": "Revisar evolución en 2 días"
    }
    response = client.put(f"/api/v1/intervenciones/{created_intervencion['id']}", json=update_data)
    assert response.status_code == 200
    
    data = response.json()
    assert data["seguimiento_requerido"] is True
    assert data["observaciones_seguimiento"] == update_data["observaciones_seguimiento"]


def test_cerrar_intervencion(client: TestClient):
    """Test para cerrar una intervención"""
    # Crear alumno e intervención
    alumno_data = {
        "numero_expediente": "INT004",
        "nombre": "Roberto",
        "apellidos": "Vázquez Herrera",
        "fecha_nacimiento": "2010-06-18",
        "curso": "6º Primaria",
        "grupo": "B"
    }
    alumno_response = client.post("/api/v1/alumnos/", json=alumno_data)
    alumno = alumno_response.json()
    
    intervencion_data = {
        "alumno_id": alumno["id"],
        "tipo_intervencion": "enfermeria",
        "motivo": "Mareo",
        "descripcion": "El alumno presenta mareo leve",
        "personal_responsable": "Enfermera",
        "gravedad": "leve"
    }
    create_response = client.post("/api/v1/intervenciones/", json=intervencion_data)
    created_intervencion = create_response.json()
    
    # Cerrar intervención
    response = client.patch(f"/api/v1/intervenciones/{created_intervencion['id']}/cerrar")
    assert response.status_code == 200
    assert "cerrada correctamente" in response.json()["message"]


def test_listar_intervenciones_alumno(client: TestClient):
    """Test para listar intervenciones de un alumno específico"""
    # Crear alumno
    alumno_data = {
        "numero_expediente": "INT005",
        "nombre": "Elena",
        "apellidos": "Ruiz Delgado",
        "fecha_nacimiento": "2008-02-14",
        "curso": "2º ESO",
        "grupo": "A"
    }
    alumno_response = client.post("/api/v1/alumnos/", json=alumno_data)
    alumno = alumno_response.json()
    
    # Crear varias intervenciones
    for i in range(3):
        intervencion_data = {
            "alumno_id": alumno["id"],
            "tipo_intervencion": "enfermeria",
            "motivo": f"Consulta {i+1}",
            "descripcion": f"Descripción de consulta {i+1}",
            "personal_responsable": "Enfermera",
            "gravedad": "leve"
        }
        client.post("/api/v1/intervenciones/", json=intervencion_data)
    
    # Listar intervenciones del alumno
    response = client.get(f"/api/v1/intervenciones/alumno/{alumno['id']}")
    assert response.status_code == 200
    
    data = response.json()
    assert isinstance(data, list)
    assert len(data) == 3
    for intervencion in data:
        assert intervencion["alumno_id"] == alumno["id"]


def test_intervencion_alumno_inexistente(client: TestClient):
    """Test para crear intervención con alumno inexistente"""
    intervencion_data = {
        "alumno_id": 999999,
        "tipo_intervencion": "enfermeria",
        "motivo": "Test",
        "descripcion": "Test descripción",
        "personal_responsable": "Test",
        "gravedad": "leve"
    }
    
    response = client.post("/api/v1/intervenciones/", json=intervencion_data)
    assert response.status_code == 404
    assert "Alumno no encontrado" in response.json()["detail"]