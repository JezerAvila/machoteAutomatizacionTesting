import pytest
import logging
from src.pages.steps.open_browser import Browser
from src.data.catalogs import Catalogs

@pytest.fixture(scope="session")
def catalogs():
    """Fixture de sesión para cargar catálogos y configurar logs una sola vez."""
    c = Catalogs()
    c.create_logs()
    return c

@pytest.fixture(scope="function")
def page():
    """Fixture de función para entregar una página limpia en cada test."""
    page_instance = Browser.get_page(headless=False)
    yield page_instance
    # El navegador se mantiene abierto o se cierra según la lógica de BrowserManager

def pytest_sessionfinish(session, exitstatus):
    """Cierre global del navegador al terminar toda la suite."""
    logging.info("Finalizando suite de pruebas: Cerrando navegador...")
    Browser.close_browser()
