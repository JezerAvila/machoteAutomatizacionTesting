import logging
import random

from src.data.catalogs import Catalogs
from src.locators.menu_locators import MenuLocators
from src.locators.prepago_locators.tel_prepago_locators import TelPrepagoLocators  as tlp
from src.pages.base_page import BasePage
from src.pages.steps.open_browser import Browser


class StepTelefoniaPrepagoPage(BasePage):

    def __init__(self, catalogs: Catalogs, page=None):

        if page is None:
            page = Browser.get_page()

        self.page = page
        super().__init__(self.page)
        self.catalogs = catalogs
        self.env = self.catalogs.env

        #datos del usuario
        self.name, self.last_name, self.second_last_name, _, self.correo = self.catalogs.data_user()
        #menu
        self.menu = self.page.get_by_role(MenuLocators.MENU[0], name=MenuLocators.MENU[1])
        self.btn_adquiere_linea = self.page.get_by_role(MenuLocators.BTN_ADQUIERE_LINEA[0],
                                                        name=MenuLocators.BTN_ADQUIERE_LINEA[1])

        self.btn_sim = self.page.get_by_role(tlp.BTN_SIM[0], name=tlp.BTN_SIM[1], exact=tlp.BTN_SIM[2])
        self.btn_esim = self.page.get_by_role(tlp.BTN_ESIM[0], name=tlp.BTN_ESIM[1], exact=tlp.BTN_ESIM[2])
        self.adquire_sim = self.page.get_by_role(tlp.TEXT_ADQUIERE_SIM[0], name=tlp.TEXT_ADQUIERE_SIM[1])
        self.ayuda = tlp.TEXT_AYUDA

        #formulario

        self.nombre = self.page.get_by_role(tlp.INPUT_NOMBRE[0], name=tlp.INPUT_NOMBRE[1])
        self.apellidos = self.page.get_by_role(tlp.INPUT_APELLIDOS[0], name=tlp.INPUT_APELLIDOS[1])
        self.email = self.page.get_by_role(tlp.INPUT_EMAIL[0], name=tlp.INPUT_EMAIL[1])
        self.telefono = self.page.get_by_role(tlp.INPUT_TEL_CONTACTO[0], name=tlp.INPUT_TEL_CONTACTO[1])
        self.direccion = self.page.get_by_role(tlp.INPUT_DIRECCION[0], name=tlp.INPUT_DIRECCION[1])
        self.num_ext = self.page.get_by_role(tlp.INPUT_NUM_EXT[0], name=tlp.INPUT_NUM_EXT[1])
        self.num_int = self.page.get_by_role(tlp.INPUT_NUM_INT[0], name=tlp.INPUT_NUM_INT[1])
        self.cp = self.page.get_by_role(tlp.INPUT_CODIGO_POSTAL[0], name=tlp.INPUT_CODIGO_POSTAL[1])
        self.colonia = self.page.get_by_role(tlp.INPUT_COLONIA[0], name=tlp.INPUT_COLONIA[1])
        self.pago = self.page.get_by_role(tlp.BTN_PAGO[0], name=tlp.BTN_PAGO[1])


    def step_get_your_line(self):
        """Metodo para adquir una linea"""
        try:
            timer = 500
            contador = 0
            logging.info("Se revisa la sección de adquirir una sim")

            self.menu.hover()
            self.btn_adquiere_linea.click()

            logging.info("Se ingresa a la sección de adquirir una sim")
            self.adquire_sim.is_visible()
            self.btn_esim.click()
            self.page.wait_for_timeout(timer)
            self.btn_sim.click()
            self.scroll("down")
            self.scroll_to_element(self.ayuda)
            self.page.locator(self.ayuda).is_visible()

            while contador < 5:
                self.scroll("up")
                if self.adquire_sim.is_visible():
                    break
                else:
                    contador += 1
            logging.info("Se navego correctamente en adquirir una sim")
            return 1
        except Exception as e:
            logging.error(f"Ocurrio un error al adquierir una linea {e}")
            return 0

    def step_get_sim(self, cantidad="100",nombre=None, apellidos=None, email=None, telefono=None, direccion=None, num_ext=None, num_int=None, cp=None):
        """
            Metodo para adquirir una sim fisica
            :cantiddd: Selecciona el paquete ejemplo 100, 100p, 200, 1000 y 2000 tiene que ser en string
            :param nombre: nombre del usuario
            :param apellidos: apellido del usuario
            :param email: email del usuario
            :param telefono: telefono del usuario
            :param direccion: direccion del usuario
            :param num_ext: num_ext del usuario
            :param num_int: num_int del usuario
            :param cp: cp del usuario
        """

        try:
            role, name = tlp.get_sim(cantidad)
            get_sim = self.page.get_by_role(role, name=name)

            if nombre is None:
                nombre = self.name
            if apellidos is None:
                apellidos = f"{self.last_name} {self.second_last_name}"
            if email is None:
                email = self.correo
            if telefono is None:
                telefono = "5569777077"
            if direccion is None:
                direccion = "Edo. Mex, Valle de Chalco"
            if num_ext is None:
                num_ext = "MZ 123"
            if num_int is None:
                num_int = "Lt 321"
            if cp is None:
                cp = "56615"

            logging.info(f"Llenando formulario de SIM para: {nombre} {apellidos}")
            
            get_sim.click()
            self.nombre.fill(nombre)
            self.apellidos.fill(apellidos)
            self.email.fill(email)
            self.telefono.fill(telefono)
            self.direccion.fill(direccion)
            self.num_ext.fill(num_ext)
            self.num_int.fill(num_int)
            self.cp.fill(cp)
            self.colonia.click()

            contenedor = self.page.locator("div.dropdown-select")
            contenedor.wait_for(state="visible")

            opciones = contenedor.locator("span")
            count = opciones.count()
            if count > 0:
                indice = random.randint(0, count - 1)
                opcion = opciones.nth(indice)
                print(opcion.inner_text())
                opcion.click()
            else:
                logging.info("No hay opciones disponibles para la colonia")
                return 0
            logging.info("Formulario de SIM completado, procediendo al pago")
            self.pago.click()
            return 1
        except Exception as e:
            logging.error(f"Error al comprar una sim: {e}")
            return 0







