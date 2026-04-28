import logging
import random

from playwright.sync_api import Page
from src.data.catalogs import Catalogs
from src.locators.menu_locators import MenuLocators as ML
from src.locators.prepago_locators.recargas_locators import RecargasLocators as RL
from src.pages.base_page import BasePage
from src.pages.steps.steps_pagos_page import PagosConekta


class RecargasPage(BasePage):

    def __init__(self, page: Page, catalogs: Catalogs):
        super().__init__(page)
        self.page = page
        self.catalogs = catalogs
        self.env = self.catalogs.env

        self.num_card = self.env["NUM_CARD"]
        self.expiracion = self.env["EXPIRATION"]
        self.cvv = self.env["CVV"]
        self.name, self.last_name, self.second_last_name, _, self.email = self.catalogs.data_user()
        self.paquetes = self.catalogs.paquetes

        # locators recargas

        self.recargas = self.page.get_by_role(ML.RECARGAS[0], name=ML.RECARGAS[1])
        self.input_tel = self.page.locator(RL.INPUT_TEL)
        self.input_email = self.page.locator(RL.INPUT_EMAIL)
        self.alerta_modal = self.page.locator(RL.ALERT_MODAL)
        self.alerta_modal_pos = self.page.locator(RL.ALERT_MODAL_POS)
        self.alerta = self.alerta_modal.get_by_text(RL.ALERT)
        self.alerta_pos = self.page.get_by_text(RL.ALERT)
        self.alerta_num_invalid = self.alerta_modal.get_by_text(RL.ALERT_NUM_INVALID)
        self.btn_aceptar = self.alerta_modal.get_by_role(RL.BTN_ACEPTAR[0], name=RL.BTN_ACEPTAR[1])
        self.siguiente = self.page.get_by_role(RL.SIGUIENTE[0], name=RL.SIGUIENTE[1])
        self.lb_tel_invalid = self.page.get_by_text(RL.LB_TEL_INVALIDO)
        self.close_modal_pos = self.alerta_modal_pos.locator(RL.CLOSE_MODAL)
        self.close_modal = self.alerta_modal.locator(RL.CLOSE_MODAL)

        #pagos conekta
        self.pagos_conekta = PagosConekta(page, self.catalogs)

    def select_recharge(self, cantidad:str):
        """Se inicia la seccion y selecccion de recargas
            :argument cantidad: La cantidad a recargar
        """
        try:
            self.recargas.click()
            logging.info(f"Se hace la recarga de {cantidad}")
            role, name = RL.get_recarga_locator(cantidad)
            card_recarga = self.page.get_by_role(role, name=name)
            card_recarga.click()
            self.page.get_by_text(f"${cantidad}*").click()
            self.page.wait_for_timeout(500)
        except Exception as e:
            logging.error(f"Error al seleccionar la recarga {e}")

    def step_recharge(self, cantidad: str, telefono=None, email=None):
        """
        Realiza una recarga de forma dinámica según la cantidad especificada.
            :param cantidad: La cantidad a recargar (ej. "50", "100", "200").
            :param telefono: El número de teléfono de 10 dígitos.
            :param email: El correo electrónico para la confirmación.
            :return cantidad, telefono y un int (1 o 0) si pasa o no...
        """
        try:
            if telefono is None:
                telefono = self.catalogs.get_random_tel()
            if email is None:
                email = self.email

            self.select_recharge(cantidad)

            logging.info(f"Se ingresa el numero {telefono}")
            self.input_tel.fill(telefono)
            self.page.wait_for_timeout(1000)

            logging.info(f"Ingresando email: {email}")
            self.input_email.fill(email)
            self.page.wait_for_timeout(1000)

            logging.info("Clic en Siguiente para proceder al pago")
            self.siguiente.click()
            self.page.wait_for_timeout(1000)
            logging.info("Procediendo al pago...")
            return cantidad, telefono, 1

        except Exception as e:
            logging.error(f"Error en la recarga {e}" )
            return None, None, 0

    def step_recharge_pos(self, cantidad:str, telefono=None):
        """Se hace la pruebas de recarga con numeros Pospago lo cuales no deberian de pasar
            :param cantidad: La card de la recarga que se quiere hacer
            :param telefono: telefono del usuario a probar
            :return: Se regresa el numero y un int (1 o 0) si pasa o no...
        """
        try:
            if telefono is None:
                telefono = self.catalogs.get_random_tel(True)

            self.select_recharge(cantidad)

            logging.info(f"Se ingresa el número {telefono}")
            self.input_tel.fill(telefono)
            logging.info("Esperando alerta de recarga...")

            self.alerta_pos.wait_for(state="visible", timeout=5000)
            if self.alerta_pos.is_visible():
                logging.info("Alerta de recarga visible, cerrando...")
                self.take_screenshot(f"recarga_alert {cantidad}")

                logging.info("Cerrando la modal...")

                self.close_modal_pos.click()
                self.close_modal.wait_for(state="visible", timeout=3000)
                logging.info("Cerrando la modal de recarga...")
                self.close_modal.click()
                return cantidad, 1
            else:
                logging.error("No se pudo ver la etiqueta de número inválido")
                return cantidad, 0
        except Exception as e:
            logging.error(f"Error en la recarga Pospago{e}" )

    def step_recharge_num_invalit(self, cantidad:str, telefono=None):
        """Se hacen pruebas de recargas con numeros que no pertencen a bait
        :argument cantidad: Se selecciona la recarga que se hara la prueba
        :argument telefono: telefono del usuario a probar
        :return: cantidad, int(1 o 0) si pasa o no...
        """
        try:
            if telefono is None:
                telefono = "1234567890"
            self.select_recharge(cantidad)
            logging.info(f"Se ingresa el numero {telefono}")
            self.input_tel.fill(telefono)
            logging.info("Esperando alerta de recarga...")
            self.alerta_num_invalid.wait_for(state="visible", timeout=5000)
            if self.alerta_num_invalid.is_visible():
                logging.info("Alerta de recarga visible, aceptando...")
                self.take_screenshot(f"recarga_alert {cantidad}")
                self.btn_aceptar.click()
                logging.info("Cerrando la modal de recarga...")
                self.close_modal.click()
                return cantidad, 1
            else:
                logging.error("No se pudo terminar el procesos de recarga de numero invalido")
                return cantidad, 0
        except Exception as e:
            logging.error(f"Error no paso la recarga de un numero no bait{e}")
            return None, 0

    def steps_recargas(self, cantidad=None, is_test=False, telefono=None, email=None):
        """Se realizan los pagos completos de una recarga de Conekta.
            :param cantidad: cantidad de pagos que se pagar
            :param is_test: Para validar la alerta si un numero no es bait
            :param telefono: telefono del usuario
            :param email: email del usuario
        """
        if cantidad is None:
            cantidad = random.choice(self.paquetes)

        logging.info(f"Se hace una recarga de Conekta con el paquete de ${cantidad}.00")
        self.step_recharge(cantidad, is_test, telefono, email)
        self.pagos_conekta.step_form_conekta()
        self.pagos_conekta.step_pay_conekta(cantidad)









