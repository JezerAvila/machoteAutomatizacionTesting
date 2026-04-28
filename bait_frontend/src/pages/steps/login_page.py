import logging

from src.data.catalogs import Catalogs
from src.pages.base_page import BasePage
from src.locators.login_locators import LoginLocators
from src.pages.steps.open_browser import Browser


class LoginPage(BasePage):

    def __init__(self, catalogs: Catalogs, page=None):
        self.page = page
        if self.page is None:
            page = Browser.get_page()
        super().__init__(page)
        self.catalogs = catalogs
        self.env = self.catalogs.env

        self.url = self.env["URL"]
        self.username_input = self.env["USER"]
        self.password_input = self.env["PASS"]

        #locator
        self.cookies = page.get_by_role(LoginLocators.BTNCOOKIES[0], name=LoginLocators.BTNCOOKIES[1])
        self.footer = page.get_by_text(LoginLocators.FOOTER, exact=True)


    def step_login(self):
        """Ejecuta el flujo de navegación al sitio después de la autenticación HTTP y hace scroll hasta el footer."""

        try:
            logging.info(f"Navegando a la URL: {self.url}")

            self.navigate(self.url)

            # Esperar a que la página cargue completamente
            self.page.wait_for_load_state("networkidle")
            logging.info("Navegación completada exitosamente")

            # Manejar el botón de cookies esperando a que aparezca
            try:
                self.cookies.wait_for(state="visible", timeout=5000)
                self.cookies.click()
                logging.info("Botón de cookies clicado y cerrado")
            except Exception as e:
                logging.info(f"Botón de cookies no apareció en el tiempo esperado {e}")

            # Realizar scroll hacia abajo hasta que el footer sea visible
            # Se usa un límite de intentos para evitar bucles infinitos
            intentos = 0
            while not self.footer.is_visible() and intentos < 10:
                logging.info(f"Haciendo scroll hacia abajo (Intento {intentos + 1})")
                self.scroll("down", amount=500)
                self.page.wait_for_timeout(1000)  # Espera un segundo para permitir la carga de contenido
                intentos += 1
            
            # Una vez visible (o tras los intentos), se asegura de que esté en pantalla
            if self.footer.is_visible():
                self.footer.scroll_into_view_if_needed()
                logging.info("Footer encontrado y centrado en la vista")
                print("Navegacion completada exitosamente")
                return self.page, 1
            else:
                logging.warning("No se logró visualizar el footer después del scroll")
                return self.page, 0
        except Exception as e:
            logging.error(f"Error durante el proceso de login y scroll: {e}")
            return None, 0













