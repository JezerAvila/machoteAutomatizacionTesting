import pytest
import logging
from src.pages.steps.login_page import LoginPage
from src.pages.steps.menus_page import MenusPage

class TestLoginNavigation:

    def test_login_and_scroll_validation(self, page, catalogs):
        """TC-01: Validar el login exitoso y el scroll hasta detectar el footer."""
        logging.info("Iniciando TC-01: Login y Validación de Scroll")
        login_page = LoginPage(catalogs, page)
        _, success = login_page.step_login()
        assert success == 1, "Error: El login falló o no se detectó el footer al hacer scroll."

    def test_navigation_menus(self, page, catalogs):
        """TC-02: Verificar que todos los menús principales sean navegables."""
        logging.info("Iniciando TC-02: Interacción con Menús")
        login_page = LoginPage(catalogs, page)
        login_page.step_login()
        
        menus = MenusPage(page, catalogs)
        success = menus.step_menus_click()
        assert success == 1, "Error: Uno o más menús no pudieron ser clickeados correctamente."
