"""
Pruebas para el módulo de alumnos
"""
import pytest
from datetime import date
from fastapi.testclient import TestClient


def test_crear_alumno(client: TestClient):
    """Test para crear un nuevo alumno"""
    alumno_data = {
        "numero_expediente": "EXP001",
        "nombre": "Juan",
        "apellidos": "Pérez García",
        "fecha_nacimiento": "2010-05-15",
        "curso": "6º Primaria",
        "grupo": "A",
        "genero": "M",
        "telefono_emergencia": "666123456",
        "contacto_emergencia_nombre": "María García",
        "contacto_emergencia_relacion": "Madre"
    }
    
    response = client.post("/api/v1/alumnos/", json=alumno_data)
    assert response.status_code == 201
    
    data = response.json()
    assert data["nombre"] == alumno_data["nombre"]
    assert data["apellidos"] == alumno_data["apellidos"]
    assert data["numero_expediente"] == alumno_data["numero_expediente"]
    assert data["activo"] is True
    assert "id" in data


def test_listar_alumnos(client: TestClient):
    """Test para listar alumnos"""
    # Primero crear un alumno
    alumno_data = {
        "numero_expediente": "EXP002",
        "nombre": "Ana",
        "apellidos": "López Martín",
        "fecha_nacimiento": "2011-03-20",
        "curso": "5º Primaria",
        "grupo": "B"
    }
    client.post("/api/v1/alumnos/", json=alumno_data)
    
    # Listar alumnos
    response = client.get("/api/v1/alumnos/")
    assert response.status_code == 200
    
    data = response.json()
    assert isinstance(data, list)
    assert len(data) >= 1


def test_obtener_alumno(client: TestClient):
    """Test para obtener un alumno específico"""
    # Crear alumno
    alumno_data = {
        "numero_expediente": "EXP003",
        "nombre": "Carlos",
        "apellidos": "Rodríguez Sánchez",
        "fecha_nacimiento": "2009-12-10",
        "curso": "1º ESO",
        "grupo": "A"
    }
    create_response = client.post("/api/v1/alumnos/", json=alumno_data)
    created_alumno = create_response.json()
    
    # Obtener alumno
    response = client.get(f"/api/v1/alumnos/{created_alumno['id']}")
    assert response.status_code == 200
    
    data = response.json()
    assert data["id"] == created_alumno["id"]
    assert data["nombre"] == alumno_data["nombre"]


def test_actualizar_alumno(client: TestClient):
    """Test para actualizar un alumno"""
    # Crear alumno
    alumno_data = {
        "numero_expediente": "EXP004",
        "nombre": "Lucía",
        "apellidos": "González Ruiz",
        "fecha_nacimiento": "2008-07-25",
        "curso": "2º ESO",
        "grupo": "B"
    }
    create_response = client.post("/api/v1/alumnos/", json=alumno_data)
    created_alumno = create_response.json()
    
    # Actualizar alumno
    update_data = {
        "curso": "3º ESO",
        "grupo": "A"
    }
    response = client.put(f"/api/v1/alumnos/{created_alumno['id']}", json=update_data)
    assert response.status_code == 200
    
    data = response.json()
    assert data["curso"] == update_data["curso"]
    assert data["grupo"] == update_data["grupo"]


def test_alumno_no_encontrado(client: TestClient):
    """Test para alumno no encontrado"""
    response = client.get("/api/v1/alumnos/999999")
    assert response.status_code == 404
    assert "Alumno no encontrado" in response.json()["detail"]


def test_crear_alumno_expediente_duplicado(client: TestClient):
    """Test para crear alumno con número de expediente duplicado"""
    alumno_data = {
        "numero_expediente": "EXP005",
        "nombre": "Pedro",
        "apellidos": "Martín López",
        "fecha_nacimiento": "2010-01-15",
        "curso": "6º Primaria",
        "grupo": "A"
    }
    
    # Crear primer alumno
    response1 = client.post("/api/v1/alumnos/", json=alumno_data)
    assert response1.status_code == 201
    
    # Intentar crear segundo alumno con mismo expediente
    response2 = client.post("/api/v1/alumnos/", json=alumno_data)
    assert response2.status_code == 400