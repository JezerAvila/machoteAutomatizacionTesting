import logging

from src.data.catalogs import Catalogs
from src.locators.menu_locators import MenuLocators
from src.pages.base_page import BasePage
from src.pages.steps.open_browser import Browser


class MenusPage(BasePage):

    def __init__(self, catalogs: Catalogs, page=None):

        if page is None:
            page = Browser.get_page()

        self.page = page
        super().__init__(self.page)
        self.catalogs = catalogs
        self.env = self.catalogs.env

        # locator menus
        self.btn_plan = self.page.get_by_role(MenuLocators.BTN_PLAN[0], name=MenuLocators.BTN_PLAN[1])
        self.recargas = self.page.get_by_role(MenuLocators.RECARGAS[0], name=MenuLocators.RECARGAS[1])
        self.asociados = self.page.get_by_role(MenuLocators.ASOCIADOS[0], name=MenuLocators.ASOCIADOS[1])
        self.btn_close = self.page.get_by_role(MenuLocators.BTN_CLOSE[0], name=MenuLocators.BTN_CLOSE[1])
        self.empresarial = self.page.get_by_role(MenuLocators.EMPRESARIAL[0], name=MenuLocators.EMPRESARIAL[1])
        self.iniciar_sesion = self.page.get_by_role(MenuLocators.INICIAR_SESION[0], name=MenuLocators.INICIAR_SESION[1])

        #menus desplegables
        self.menu = self.page.get_by_role(MenuLocators.MENU[0], name=MenuLocators.MENU[1])
        self.btn_prepago = self.page.get_by_role(MenuLocators.BTN_PREPAGO[0], name=MenuLocators.BTN_PREPAGO[1])
        self.btn_pospago = self.page.get_by_role(MenuLocators.BTN_POSPAGO[0], name=MenuLocators.BTN_POSPAGO[1])
        self.btn_mi_bait = self.page.get_by_role(MenuLocators.BTN_MI_BAIT[0], name=MenuLocators.BTN_MI_BAIT[1])
        self.btn_ayuda = self.page.get_by_role(MenuLocators.BTN_AYUDA[0], name=MenuLocators.BTN_AYUDA[1])
        self.btn_esim = self.page.get_by_role(MenuLocators.BTN_ESIM[0], name=MenuLocators.BTN_ESIM[1])
        self.btn_mapa =  self.page.get_by_role(MenuLocators.BTN_MAPA[0], name=MenuLocators.BTN_MAPA[1])


        #submenu prepago
        self.btn_adquiere_linea = self.page.get_by_role(MenuLocators.BTN_ADQUIERE_LINEA[0], name=MenuLocators.BTN_ADQUIERE_LINEA[1])
        self.btn_cambiate_bait = self.page.get_by_role(MenuLocators.BTN_CAMBIATE_BAIT[0], name=MenuLocators.BTN_CAMBIATE_BAIT[1]).nth(1)
        self.btn_recargas = self.page.locator(MenuLocators.BTN_RECARGAS)
        self.banner = self.page.get_by_role("banner")
        self.btn_paquetes = self.banner.get_by_role(MenuLocators.BTN_PAQUETES[0], name=MenuLocators.BTN_PAQUETES[1], exact=True)
        self.btn_promociones = self.page.get_by_role(MenuLocators.BTN_PROMOCIONES[0], name=MenuLocators.BTN_PROMOCIONES[1])
        self.btn_paq_inter = self.banner.get_by_role(MenuLocators.BTN_PAQ_INT[0], name=MenuLocators.BTN_PAQ_INT[1])

    def step_menus_click(self):
        # Se hace click en los menus principales
        try:
            logging.info("Se hace click en los menus principales")
            self.btn_plan.click()
            self.page.wait_for_timeout(2000)
            self.recargas.click()
            self.page.wait_for_timeout(1000)
            self.asociados.click()
            self.page.wait_for_timeout(1000)
            self.btn_close.click()
            self.page.wait_for_timeout(1000)
            self.empresarial.click()
            self.page.wait_for_timeout(1000)
            self.iniciar_sesion.click()
            self.page.wait_for_timeout(1000)
            self.btn_plan.click()
            return 1
        except Exception as e:
            logging.error(f"Error en los menus clickeables: {e}")
            return 0

    def step_menu_dropdown(self):
        #Se coloca el maouse sobre el menu desplegable
        try:
            time = 500
            logging.info("Se pasa el mouse en los menus dropdowns principales")

            self.menu.hover()
            self.page.wait_for_timeout(time)
            self.btn_prepago.hover()
            self.page.wait_for_timeout(time)
            self.btn_pospago.hover()
            self.page.wait_for_timeout(time)
            self.btn_mi_bait.hover()
            self.page.wait_for_timeout(time)
            self.btn_ayuda.hover()
            self.page.wait_for_timeout(time)
            self.btn_esim.hover()
            self.page.wait_for_timeout(time)
            self.btn_mapa.hover()
            self.page.wait_for_timeout(time)
            logging.info("Se mostraron los menus dropdowns principales")
            return 1
        except Exception as e:
            logging.error(f"Error en el menu dropdowns: {e}")
            return 0

    def step_sub_menu_prepago(self):
        try:
            time = 500
            logging.info("Se hace click en los sub menus principales")
            self.menu.hover()
            self.page.wait_for_timeout(time)

            self.btn_prepago.hover()
            self.page.wait_for_timeout(time)

            self.btn_adquiere_linea.hover()
            self.page.wait_for_timeout(time)

            self.btn_cambiate_bait.hover()
            self.page.wait_for_timeout(time)

            self.btn_recargas.hover()
            self.page.wait_for_timeout(time)
            self.btn_paquetes.hover()
            self.page.wait_for_timeout(time)

            self.btn_promociones.hover()
            self.page.wait_for_timeout(time)

            self.btn_paq_inter.hover()
            self.page.wait_for_timeout(time)
            return 1
        except Exception as e:
            logging.error(f"Error en el submenu prepago: {e}")
            return 0





