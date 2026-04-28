import time

from src.data.catalogs import Catalogs
from src.pages.steps.login_page import LoginPage
from src.pages.steps.open_browser import Browser
from src.pages.steps.recargas_page import RecargasPage
from src.utils.helpers import enviroment_test
import logging

# Press the green button in the gutter to run the script.
if __name__ == '__main__':
    enviroment_test("qa")
    catalogos = Catalogs()
    catalogos.create_logs()

    logging.info("Iniciando ejecución principal")

    page = Browser.get_page()

    login = LoginPage(catalogos)
    recargas = RecargasPage(page, catalogos)
    login.step_login()
    #login.step_menus_click()

    time.sleep(2)
    #recargas.step_recharge(cantidad="125")
    #recargas.step_recharge_pos(cantidad="125")
    recargas.step_recharge_num_invalit(cantidad="125")
    #paquetes = catalogos.paquetes

    """for paquete in paquetes:
        print(paquete)
        recargas.step_recharge(cantidad=paquete, is_test=True)
        #recargas.steps_recargas(cantidad=paquete)"""


print("hola mundo")




