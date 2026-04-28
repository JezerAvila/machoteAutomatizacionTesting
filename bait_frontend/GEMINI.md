# GEMINI.md - Mandatos y Seguimiento

Este archivo registra las decisiones arquitectónicas, mandatos de usuario y el progreso del proyecto.

## Mandatos del Usuario
- **Estructura:** Seguir patrón Page Object Model (POM).
- **Localizadores:** Mantener constantes de elementos en `src/locators/`.
- **Código:** Funciones en inglés, comentarios en español.
- **Pruebas:** Mantener scripts de prueba separados por módulo/funcionalidad para mejorar la mantenibilidad.
- **Documentación:** Actualizar `README.md` y `GEMINI.md` con cada cambio relevante.
- **Mejores Prácticas:**
    - Uso de `pytest-playwright` para gestión de fixtures.
    - Selectores robustos (preferir `data-testid`, `role` o etiquetas semánticas).
    - Esperas automáticas de Playwright.

## Estado Actual del Proyecto
- [x] **Arquitectura Base:** Estructura de carpetas (`src/`, `tests/`, `resources/`, `etc/`) definida y funcional.
- [x] **Gestión de Entornos:** Implementación de carga dinámica de variables desde `etc/.env.qa` a través de `DataService` y `Catalogs`.
- [x] **Manejo de Navegador:** `BrowserManager` centraliza la inicialización de Playwright, soportando **Basic Auth** a nivel de contexto.
- [x] **BasePage:** Funcionalidades de Screenshot y Scroll (Elemento, Up, Down, Left, Right) implementadas.
- [x] **Módulo Login:** Implementado con lógica de scroll persistente hasta detectar el footer.
- [x] **Módulo Recargas:** Implementado con soporte para locators dinámicos según el monto de recarga (`RecargasLocators`).
- [x] **Grabación de Video:** Configurada tanto en `BrowserManager` como en `pytest.ini` para almacenar videos en la carpeta `reports/`.
- [x] **Reporteo:** Generación de archivos log en `tmp/logs/` y reportes interactivos HTML con Plotly en `reports/`.
- [x] **Pruebas:** Arquitectura modular con `conftest.py` para separar pruebas por funcionalidad (`tests/test_login_navigation.py`, `tests/test_recargas.py`, etc.).

## Notas de Desarrollo & Decisiones Técnicas
- **Autenticación:** Se utiliza `http_credentials` en `browser.new_context` para manejar ventanas emergentes de autenticación básica de forma nativa.
- **Datos Aleatorios:** Se utiliza `DataService` para extraer nombres, apellidos y correos desde `resources/jsons/data.json`, permitiendo pruebas variadas.
- **Scroll Robusto:** El flujo de login incluye un bucle que desplaza la página hacia abajo hasta que el footer es visible, mitigando problemas de carga asíncrona.
- **Integración Continua:** Preparado para ejecución en modo `headless` configurable desde `Browser.get_page()`.

## Próximos Pasos (Backlog)
- [ ] Implementar validaciones de pasarela de pago (Conekta).
- [ ] Expandir la cobertura de tests en la carpeta `tests/`.
- [ ] Refactorizar `main.py` para separar lógica de demo de lógica de ejecución productiva.
