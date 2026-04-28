# Bait Frontend Automation Project

Este proyecto es una suite de automatización robusta para la interfaz de usuario de **Bait**, desarrollada utilizando **Python**, **Playwright** y **Pytest**. Sigue el patrón de diseño **Page Object Model (POM)** para garantizar la escalabilidad y el mantenimiento del código.

---

## 🛠️ Requisitos de Entorno

Para trabajar en este proyecto, se recomienda la siguiente configuración:

### 1. IDE Recomendado
- **PyCharm (Professional o Community):** El proyecto incluye configuraciones de la carpeta `.idea/` optimizadas para este IDE.
- **Visual Studio Code:** También es compatible, asegurándose de tener instalada la extensión de Python.

### 2. Lenguaje y Herramientas
- **Python 3.10+**: Asegúrate de tener Python instalado y agregado al PATH.
- **Gestor de paquetes pip**: Generalmente incluido con Python.
- **Navegadores de Playwright**: Chromium, Firefox y Webkit.

---

## 🚀 Configuración Inicial (Step-by-Step)

### 1. Clonar el repositorio
```bash
git clone <url-del-repositorio>
cd bait_frontend
```

### 2. Crear y Activar Entorno Virtual
Es fundamental usar un entorno virtual para aislar las dependencias:
```bash
# Crear entorno virtual
python -m venv .venv

# Activar en Windows (PowerShell)
.\.venv\Scripts\Activate.ps1

# Activar en Windows (CMD)
.\.venv\Scripts\activate.bat
```

### 3. Instalar Dependencias
Instala todas las librerías necesarias listadas en el archivo de requerimientos:
```bash
pip install -r etc/requirements.txt
```

### 4. Instalar Motores de Playwright
Playwright necesita descargar los binarios de los navegadores que utilizará:
```bash
pip install playwright 
```

---

## ⚙️ Configuración de Variables de Entorno

El proyecto utiliza archivos `.env` dentro de la carpeta `etc/` para gestionar credenciales y URLs según el ambiente.

Crea o edita el archivo `etc/.env.qa` con la siguiente estructura (ejemplo):
```env
URL=https://tu-sitio-de-prueba.com
RESOURCES_DIR=resources/jsons
USER=tu_usuario_basic_auth
PASS=tu_password_basic_auth
EMAIL=ejemplo@yopmail.com
DN=5512345678,5587654321
NAME_CARD=Test User
NUM_CARD=1234567812345678
EXPIRATION=12/28
CVV=123
```
*Nota: El campo `DN` acepta múltiples números separados por comas, el sistema seleccionará uno aleatoriamente.*

---

## 📂 Estructura del Proyecto

```text
bait_frontend/
├── etc/                # Archivos de configuración (.env, requirements.txt)
├── resources/          # Archivos estáticos (JSONs de datos, imágenes, PDFs)
├── src/
│   ├── data/           # Servicios de datos y carga de catálogos
│   ├── locators/       # Localizadores centralizados por página
│   ├── modules/        # Lógica de negocio/pasos reutilizables
│   ├── pages/          # Implementación POM (BasePage y clases de página)
│   └── utils/          # Helpers, gestión del navegador y logs
├── tests/              # Scripts de prueba Pytest
├── reports/            # Artefactos de salida (Videos, Screenshots, HTML)
├── tmp/logs/           # Archivos de log generados en tiempo real
└── main.py             # Script de entrada para ejecuciones rápidas/demo
```

---

## 🧪 Ejecución

### 1. Vía Pytest (Recomendado para testing)
Ejecuta todas las pruebas en paralelo o individualmente:
```bash
# Ejecutar todas las pruebas
pytest

# Ejecutar con reporte detallado
pytest -v
```
*La configuración de `tests/pytest.ini` gestiona automáticamente la toma de screenshots y videos en caso de fallo.*

### 1.-  Busqueda de elementos con la herramienta de playwright codegen
* npx playwright codegen url

### 2. Vía script principal (`main.py`)
Ideal para depuración o demostraciones de flujo completo:
```bash
python main.py
```

---

## 📊 Reportes y Logs
- **Screenshots y Videos:** Se almacenan en la carpeta `reports/` después de cada ejecución de prueba.
- **Logs:** Se generan archivos `.log` en `tmp/logs/` con el detalle técnico de cada paso ejecutado.
- **Reporte HTML Interactivo:** Al finalizar ejecuciones vía `main.py`, se genera un reporte gráfico interactivo en `reports/`.

---

## 📝 Buenas Prácticas
- **Naming:** Funciones en inglés (`step_login`), comentarios en español.
- **POM:** No realizar acciones directas sobre la página en los tests; usar las clases de `src/pages/`.
- **Locators:** Siempre definirlos en `src/locators/` para facilitar cambios globales.
