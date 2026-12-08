# Historial de versiones

## v1.0.0
- Primera versión de **TaskManager** con API REST en Flask y persistencia en SQLite (`app.py`).
- Implementación de pruebas automatizadas con `pytest` en `tests/test_app.py` (CP01 a CP04).
- Configuración de flujos de Integración Continua (`ci.yml`) y Entrega Continua (`cd.yml`) en GitHub Actions.

## v1.0.1
- Corrección del error en `create_task` (`app.py`) que asignaba el estado `"en_proceso"` en lugar de `"pendiente"` al registrar una nueva tarea.
- Actualización de `cd.yml` para ejecutar `pytest` antes de generar el artefacto y dispararse con etiquetas `v*`.
- Validación satisfactoria de las 4 pruebas automatizadas (CP01–CP04).
