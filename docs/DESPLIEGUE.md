# Procedimiento de Despliegue — TaskManager

Este documento describe cómo instalar, configurar y ejecutar **TaskManager** en un entorno nuevo.

---

## 1. Requisitos del entorno
- **Sistema operativo:** Linux, Windows o macOS.
- **Python:** 3.12 o superior.
- **Gestor de paquetes:** `pip`.
- **Dependencias del proyecto** (incluidas en `requirements.txt`):
  - `Flask>=3.0.0`
  - `pytest>=8.0.0`
  - `gunicorn>=21.2.0` (para ejecución en producción en Linux/Render)

---

## 2. Versión que se instalará
- **Versión:** `v1.0.1`
- **Artefacto generado por GitHub Actions:** `TaskManager-v1.zip`

---

## 3. Procedimiento para descargar el paquete
1. Ingresar al repositorio en GitHub.
2. Ir a la pestaña **Actions** y seleccionar la ejecución exitosa del workflow **Entrega Continua** correspondiente a la versión `v1.0.1` (o ir a **Releases** y descargar el paquete de la versión `v1.0.1`).
3. En la sección **Artifacts**, descargar **`TaskManager-v1.zip`**.

---

## 4. Instrucciones para extraer los archivos
Crear una carpeta de destino y extraer el contenido del paquete `.zip`:

**En Linux / macOS:**
```bash
mkdir -p ~/taskmanager
unzip TaskManager-v1.zip -d ~/taskmanager
cd ~/taskmanager
```

**En Windows (PowerShell):**
```powershell
mkdir C:\taskmanager
Expand-Archive -Path TaskManager-v1.zip -DestinationPath C:\taskmanager
cd C:\taskmanager
```

---

## 5. Configuración necesaria
1. (Opcional, recomendado) Crear y activar un entorno virtual:
   ```bash
   python -m venv venv
   # Linux/macOS:
   source venv/bin/activate
   # Windows:
   venv\Scripts\activate
   ```
2. Instalar las dependencias del sistema:
   ```bash
   pip install -r requirements.txt
   ```
3. La base de datos SQLite (`tasks.db`) se crea automáticamente al iniciar la aplicación. Si se desea usar otra ruta, definir la variable de entorno `TASKMANAGER_DB`.

---

## 6. Comando para ejecutar el sistema
**En entorno de desarrollo / pruebas:**
```bash
python app.py
```

**En entorno de producción (Linux / Render):**
```bash
gunicorn app:app
```

---

## 7. Procedimiento para comprobar que funciona
1. Abrir un navegador o usar `curl` en la dirección donde corre el servicio (por defecto `http://127.0.0.1:5000` en local, o la URL asignada en Render).
2. Verificar el endpoint de salud:
   ```bash
   curl http://127.0.0.1:5000/health
   ```
   Debe responder con código `200` y el JSON:
   ```json
   {"status": "ok"}
   ```
3. Abrir `http://127.0.0.1:5000/` en el navegador y comprobar que carga la interfaz de **TaskManager** y permite registrar, consultar y eliminar tareas.

---

## 8. Problemas que podrían presentarse y cómo resolverlos

| Problema | Causa probable | Solución |
| :--- | :--- | :--- |
| `No module named flask` o `pytest` | No se instalaron las dependencias o no está activo el entorno virtual. | Activar el entorno virtual y ejecutar `pip install -r requirements.txt`. |
| `Could not open requirements file` | Se escribió mal el nombre del archivo o no se está en la carpeta correcta. | Verificar con `ls` o `dir` que exista `requirements.txt` en el directorio actual. |
| El puerto `5000` está ocupado | Otro proceso está usando el mismo puerto. | Cerrar el proceso anterior o ejecutar Flask en otro puerto: `flask --app app run --port 8000`. |
| Error de permisos al crear `tasks.db` | El usuario no tiene permisos de escritura en la carpeta actual. | Asignar permisos a la carpeta o definir `TASKMANAGER_DB` apuntando a una ruta con permisos de escritura. |
