from playwright.sync_api import sync_playwright, Page

import logging
import os
from dotenv import load_dotenv


class BrowserManager:
    """
    Gestiona el ciclo de vida del navegador Playwright (inicialización y cierre).
    """

    def __init__(self, headless: bool = False, slow_mo: int = 1000, http_credentials: dict = None):
        logging.info("Iniciando Playwright y lanzando el navegador")
        self._playwright = sync_playwright().start()
        self.browser = self._playwright.chromium.launch(headless=headless, slow_mo=slow_mo)
        # Forzar el locale a inglés y zona horaria genérica
        # Se agregan las credenciales HTTP si se proporcionan para manejar la autenticación básica
        # Se habilita la grabación de video en la carpeta 'reports/'
        self.context = self.browser.new_context(
            locale="en-US", 
            timezone_id="America/New_York",
            http_credentials=http_credentials,
            record_video_dir="reports/"
        )
        self.page = self.context.new_page()

    def close(self):
        """
        Cierra el navegador y detiene la instancia de Playwright.
        """
        logging.info("Cerrando el navegador")
        self.browser.close()
        self._playwright.stop()


def setup_browser(headless: bool = False, http_credentials: dict = None) -> Page:
    """
    Función de utilidad para abrir el navegador y obtener la página.

    Args:
        headless (bool): Si se debe ejecutar el navegador en modo headless.
        http_credentials (dict): Diccionario con 'username' y 'password' para Basic Auth.

    Returns:
        tuple: (objeto Page de Playwright, instancia de BrowserManager)
    """
    manager = BrowserManager(headless=headless, http_credentials=http_credentials)
    return manager.page


def enviroment_test(ambiente="qa"):

    environment = os.getenv('ENVIRONMENT', ambiente)
    dotenv_path = os.path.join('etc', f'.env.{environment}')

    # Load the base .env.dev file first, then the environment-specific one
    load_dotenv(os.path.join('etc', '.env.qa'))
    load_dotenv(dotenv_path)
