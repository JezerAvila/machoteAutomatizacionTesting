import logging

from src.data.catalogs import Catalogs
from src.pages.base_page import BasePage
from playwright.sync_api import Page
from src.locators.pagos_locators import PagosConektaLocators as PConekta
from src.locators.pagos_locators import PagosPayPalLocators as PPP
from src.locators.prepago_locators.recargas_locators import RecargasLocators as RL

class PagosBait(BasePage):

    def __init__(self, page: Page, catalogs: Catalogs):
        super().__init__(page)
        self.catalogs = catalogs
        self.env = self.catalogs.env
        self.telefono = self.catalogs.get_random_tel()
        self.num_card = self.env["NUM_CARD"]
        self.expiracion = self.env["EXPIRATION"]
        self.cvv = self.env["CVV"]
        self.name, self.last_name, self.second_last_name, _, self.email = self.catalogs.data_user()
        self.paquetes = self.catalogs.paquetes


class PagosConekta(PagosBait):

    def __init__(self, page: Page, catalogs: Catalogs):
        super().__init__(page, catalogs)

        # locators conekta
        #campos de pago
        self.iframe = PConekta.DATA_PAY
        self.num_card_ck = PConekta.NUM_CARD
        self.expiracion_ck = PConekta.EXPIRATION
        self.cvv_ck = PConekta.CVV
        self.name_card_user = PConekta.NAME_USER_CARD
        self.ver_datalles = PConekta.VER_DATALLES

        #Formulario
        self.btn_pagar = page.get_by_role(PConekta.BTN_PAGAR_AHORA[0], name=PConekta.BTN_PAGAR_AHORA[1])
        self.cb_tyc = page.get_by_role(PConekta.CB_TYC[0], name=PConekta.CB_TYC[1])
        self.cb_inf = page.get_by_role(PConekta.CB_INF[0], name=PConekta.CB_INF[1])
        self.cb_cargo_rec = page.get_by_role(PConekta.CB_CARGO_RECURRENTE[0], name=PConekta.CB_CARGO_RECURRENTE[1])
        self.alerta_pago = page.get_by_text(PConekta.ALERTA_PAGO)
        self.btn_aceptar = page.get_by_role(RL.BTN_ACEPTAR[0], name=RL.BTN_ACEPTAR[1])


    def step_form_conekta(self):
        """Realiza el llenado de los datos de pago en el componente de Conekta."""
        logging.info("Iniciando llenado de formulario con Conekta")
        try:
            self.page.wait_for_timeout(3000)
            self.page.wait_for_selector(self.iframe, timeout=30000)

            # Usar frame_locator para acceder al contenido interno del iframe
            conekta_frame = self.page.frame_locator(self.iframe)

            card_input = conekta_frame.get_by_label(self.num_card_ck)

            card_input.wait_for(state="visible", timeout=10000)

            logging.info(f"Llenando el número de tarjeta: {self.num_card}")
            card_input.fill(self.num_card)

            expiration_input = conekta_frame.get_by_role(self.expiracion_ck)

            logging.info("LLenando el campo de expiración")
            expiration_input.fill(self.expiracion)

            cvv_input = conekta_frame.get_by_role(self.cvv_ck[0], name=self.cvv_ck[1])
            logging.info("Llenando el campo de CVV")
            cvv_input.fill(self.cvv)

            logging.info(f"Llenando el campo de nombre {self.name} {self.last_name}")
            name_holder = conekta_frame.get_by_role(self.name_card_user[0], name=self.name_card_user[1])
            name_holder.fill(self.name + " " + self.last_name)

            ver_detalles = conekta_frame.get_by_role(self.ver_datalles[0], name=self.ver_datalles[1])
            ver_detalles.click()
            logging.info("Finalizado el llenado de datos de la tarjeta...")
            self.page.wait_for_timeout(1000)

            return self.telefono, 1
        except Exception as e:
            logging.error(f"Error al intentar llenar los datos en Conekta: {e}")
            # Si falla por timeout, tomamos una captura para depuración
            self.take_screenshot("error_conekta_iframe")
            return None, 0

    def step_pay_conekta(self, cantidad):
        try:
            """Se realiza el proceso de pago con Conekta."""
            logging.info("Iniciando el proceso de pago Conekta")
            paquete, total = RL.get_data_pay_locator(cantidad)

            paquete = self.page.get_by_text(paquete)
            assert f"${cantidad}*" in paquete.inner_text()
            logging.info("Es el paquete correcto")

            subtotal = self.page.get_by_text(total).nth(1)
            assert f"${cantidad}.00" in subtotal.inner_text()
            logging.info("Es el subtotal correcto")

            total = self.page.get_by_text(total).nth(2)
            assert f"${cantidad}.00" in total.inner_text()
            logging.info("Es el total correcto")

            self.cb_cargo_rec.first.check()
            self.cb_cargo_rec.first.uncheck()

            self.btn_pagar.first.click()
            self.cb_tyc.first.check()
            self.cb_inf.first.check()
            self.btn_pagar.first.click()

            logging.info("Finalizado el proceso de pago Conekta")

            self.page.wait_for_timeout(2000)
            alerta = self.alerta_pago.first

            alerta.wait_for(state="visible", timeout=15000)
            logging.info("la alerta se mostro correctamente")

            self.btn_aceptar.first.click()
            logging.info("Pago realizado en Conekta con exito")
            return 1
        except Exception as e:
            logging.error(f"Error al intentar pago Conekta: {e}")
            return 0



class PagosPayPal(PagosBait):
    """Se genera una clase para los pagos con paypal"""
    def __init__(self, page: Page, catalogs: Catalogs):
        super().__init__(page, catalogs)

        self.iframe = PPP.DATA_PAY_PAL
