from src.data.catalogs import Catalogs
from src.utils.helpers import enviroment_test, BrowserManager


class Browser:
    _page = None
    _manager = None

    @classmethod
    def get_page(cls, ambiente="qa", headless=False):
        """
        Abre el navegador si no existe, o devuelve la instancia actual (Patrón Singleton).
        Esto permite importar y llamar a Browser.get_page() desde cualquier archivo 
        para obtener el Page activo sin abrir ventanas de Chrome duplicadas.
        """
        if cls._page is None:
            enviroment_test(ambiente)

            catalogos = Catalogs()
            http_creds = {
                "username": catalogos.env["USER"],
                "password": catalogos.env["PASS"]
            }

            cls._manager = BrowserManager(headless=headless, http_credentials=http_creds)

            cls._page = cls._manager.page

        return cls._page

    @classmethod
    def close_browser(cls):
        """Cierra la sesión actual del navegador si existe."""
        if cls._manager:
            cls._manager.close()
            cls._manager = None
            cls._page = None
