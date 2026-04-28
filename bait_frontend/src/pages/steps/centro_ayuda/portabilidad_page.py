import logging

from pandas.core.interchange.from_dataframe import primitive_column_to_ndarray

from src.data.catalogs import Catalogs
from src.locators import pagos_locators
from src.locators.centro_ayuda_locators.portabilidad_locators import PortabilidadLocators as PL
from src.locators.menu_locators import MenuLocators
from src.pages.base_page import BasePage
from src.pages.steps.open_browser import Browser


class StepPortabilidad(BasePage):

    def __init__(self, catalogs: Catalogs, page=None):

        if page is None:
            page = Browser.get_page()

        self.page = page
        super().__init__(self.page)
        self.catalogs = catalogs
        self.env = self.catalogs.env
        self.num_ime = self.env["IME"]
        self.num_nip = self.env["NIP"]
        self.num_iccid_no = self.env["ICCID_NO_ACTIVO"]
        self.num_iccid = self.env["ICCID"]


        self.name, self.last_name, self.second_last_name, _, self.correo = self.catalogs.data_user()

        #locator menu
        self.menu = self.page.get_by_role(MenuLocators.MENU[0], name=MenuLocators.MENU[1])
        self.btn_ayuda = self.page.get_by_role(MenuLocators.BTN_AYUDA[0], name=MenuLocators.BTN_AYUDA[1])
        self.portabilidad = self.page.get_by_role(PL.PORTABILIDAD[0], name=PL.PORTABILIDAD[1], exact=PL.PORTABILIDAD[2])

        #locators portabilidad
        self.alerta_portabilidad = self.page.get_by_text(PL.ALERTA_PORTABILIDAD)
        self.num_a_portar = self.page.get_by_role(PL.NUMERO_A_PORTAR[0], name=PL.NUMERO_A_PORTAR[1])
        self.conf_num = self.page.get_by_role(PL.CONF_NUM_A_PORTAR[0], name=PL.CONF_NUM_A_PORTAR[1])
        self.ime = self.page.get_by_role(PL.IME[0], name=PL.IME[1])
        self.nip = self.page.get_by_role(PL.NIP[0], name=PL.NIP[1])
        self.no_sim = self.page.get_by_role(PL.NO_SIM[0], name=PL.NO_SIM[1])
        self.si_sim = self.page.get_by_role(PL.SI_SIM[0], name=PL.SI_SIM[1], exact=PL.SI_SIM[2])
        self.iccid = self.page.get_by_role(PL.ICCID[0], name=PL.ICCID[1])
        self.aceptar_alert = self.page.get_by_role(PL.ACEPTAR_ALERT[0], name=PL.ACEPTAR_ALERT[1])
        self.nombre = self.page.get_by_role(PL.NOMBRE[0], name=PL.NOMBRE[1])
        self.apellidos = self.page.get_by_role(PL.APELLIDOS[0], name=PL.APELLIDOS[1])
        self.num_contac = self.page.get_by_role(PL.NUM_CONTACTO[0], name=PL.NUM_CONTACTO[1])
        self.email = self.page.get_by_role(PL.EMAIL[0], name=PL.EMAIL[1])
        self.tyc = self.page.get_by_role(PL.TYC[0], name=PL.TYC[1])
        self.solicitar_port = self.page.get_by_role(PL.SOLICITAR_PORTA[0], name=PL.SOLICITAR_PORTA[1])
        self.error_porta = self.page.get_by_text(PL.ERROR_PORTA)


    def step_portabilidad(self, tel_a_portar=None, ime=None, nip=None, iccid=None, nombre=None, apellidos=None, num_contac=None, email=None):
        """
            Se hace la automatizacion de la portabilidad
            :param tel_a_portar: Telefono para hacer la portabilidad
            :param ime: Ime de la portabilidad: Ime del telefono
            :param nip: El nip de la portabilidad
            :param iccid: El num de serie de sim
            :param nombre: Nombre del usuario
            :param apellidos: Apellidos del usuario
            :param num_contac: Numero de contacto
            :param email: Email del usuario
        """
        try:
            if tel_a_portar is None:
                tel_a_portar = "5569777077"
            if ime is None:
                ime = self.num_ime
            if nip is None:
                nip = self.num_nip
            if iccid is None:
                iccid = self.num_iccid_no
            if nombre is None:
                nombre = self.name
            if apellidos is None:
                apellidos = f"{self.last_name} {self.second_last_name}"
            if num_contac is None:
                num_contac = "3342888834"
            if email is None:
                email = self.correo

            logging.info("Se hace click en los menus para hacer la portabilidad")
            self.menu.click()
            self.btn_ayuda.click()
            self.portabilidad.click()


            logging.info("Se trata de hacer la portabilidad")
            self.alerta_portabilidad.is_visible()
            assert "llena este formulario para iniciar tu proceso de portabilidad" in self.alerta_portabilidad.inner_text()

            self.num_a_portar.fill(tel_a_portar)
            self.conf_num.fill(tel_a_portar)
            self.ime.fill(ime)
            self.ime.press("Enter")
            self.page.wait_for_timeout(1000)
            self.nip.fill(nip)

            logging.info("Seleccionando que sí se tiene una SIM Bait")
            self.si_sim.click()

            # Esperar a que el campo ICCID sea visible y estable
            self.iccid.wait_for(state="visible", timeout=5000)

            logging.info(f"Llenando ICCID: {iccid}")

            # Simulamos el tecleado humano, letra por letra
            self.iccid.press_sequentially(iccid, delay=100)

            logging.info("Se espera validación del ICCID...")
            self.page.wait_for_timeout(4000) # Tiempo para que el backend/script valide el ICCID
            
            # Si aparece una alerta de error después del Tab, la manejamos
            if self.aceptar_alert.is_visible(timeout=5000):
                logging.warning("Apareció alerta de ICCID, aceptando...")
                self.page.wait_for_timeout(5000)
                self.aceptar_alert.click()
                self.no_sim.click()

            logging.info("Se llenan los datos del usuario")
            self.nombre.fill(nombre)
            self.apellidos.fill(apellidos)
            self.num_contac.fill(num_contac)
            self.email.fill(email)

            logging.info("Se aceptan los terminos y condiciones")
            self.tyc.check()
            self.page.wait_for_timeout(1000)
            self.solicitar_port.click()
            self.page.wait_for_timeout(1000)
            if self.error_porta.is_visible(timeout=2000):
                logging.error("Error al hacer la portabilidad")
                return 0
            else:
                logging.info("Se hacer la portabilidad")
                return 1
        except Exception as e:
            logging.error(f"Error al hacer la portabilidad {e}")
            return 0








