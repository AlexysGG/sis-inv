import sqlite3
import pytest

from app import create_app


@pytest.fixture
def client(tmp_path):
    db_file = tmp_path / "test_tasks.db"
    app = create_app({"TESTING": True, "DATABASE": str(db_file)})
    with app.test_client() as client:
        yield client, db_file


def test_cp01_crear_una_tarea(client):
    """CP01: Crear una tarea -> Código 201, estado 'pendiente' y mensaje esperado."""
    test_client, db_file = client
    payload = {
        "title": "Revisar inventario",
        "assignee": "Ana",
        "description": "Conteo semanal",
        "priority": "alta",
    }
    response = test_client.post("/api/tasks", json=payload)
    assert response.status_code == 201

    data = response.get_json()
    assert data["message"] == "Tarea registrada correctamente."
    assert data["task"]["id"] == 1
    assert data["task"]["title"] == "Revisar inventario"
    assert data["task"]["assignee"] == "Ana"
    assert data["task"]["description"] == "Conteo semanal"
    assert data["task"]["priority"] == "alta"
    assert data["task"]["status"] == "pendiente"

    conn = sqlite3.connect(db_file)
    row = conn.execute(
        "SELECT title, assignee, description, priority, status FROM tasks WHERE id = 1"
    ).fetchone()
    conn.close()
    assert row == ("Revisar inventario", "Ana", "Conteo semanal", "alta", "pendiente")


def test_cp02_consultar_tareas_por_prioridad(client):
    """CP02: Consultar tareas por prioridad -> Código 200 y solo tareas con prioridad 'alta'."""
    test_client, _ = client
    test_client.post(
        "/api/tasks",
        json={
            "title": "Revisar inventario",
            "assignee": "Ana",
            "description": "Conteo semanal",
            "priority": "alta",
        },
    )
    test_client.post(
        "/api/tasks",
        json={
            "title": "Actualizar catálogo",
            "assignee": "Luis",
            "description": "Cambios menores",
            "priority": "baja",
        },
    )

    response = test_client.get("/api/tasks?priority=alta")
    assert response.status_code == 200

    tasks = response.get_json()["tasks"]
    assert len(tasks) == 1
    assert tasks[0]["title"] == "Revisar inventario"
    assert tasks[0]["priority"] == "alta"


def test_cp03_cambiar_estado_tarea(client):
    """CP03: Cambiar el estado de una tarea -> Código 200, estado 'en_proceso' y mensaje esperado."""
    test_client, db_file = client
    test_client.post(
        "/api/tasks",
        json={
            "title": "Revisar inventario",
            "assignee": "Ana",
            "description": "Conteo semanal",
            "priority": "alta",
        },
    )

    response = test_client.patch("/api/tasks/1/status", json={"status": "en_proceso"})
    assert response.status_code == 200

    data = response.get_json()
    assert data["message"] == "Estado actualizado correctamente."
    assert data["task"]["status"] == "en_proceso"

    conn = sqlite3.connect(db_file)
    row = conn.execute("SELECT status FROM tasks WHERE id = 1").fetchone()
    conn.close()
    assert row == ("en_proceso",)


def test_cp04_eliminar_tarea_existente(client):
    """CP04: Eliminar una tarea existente -> Código 200, eliminada de BD y mensaje esperado."""
    test_client, db_file = client
    test_client.post(
        "/api/tasks",
        json={
            "title": "Revisar inventario",
            "assignee": "Ana",
            "description": "Conteo semanal",
            "priority": "alta",
        },
    )

    response = test_client.delete("/api/tasks/1")
    assert response.status_code == 200
    assert response.get_json()["message"] == "Tarea eliminada correctamente."

    conn = sqlite3.connect(db_file)
    row = conn.execute("SELECT id FROM tasks WHERE id = 1").fetchone()
    conn.close()
    assert row is None
