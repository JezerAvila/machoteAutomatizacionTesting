from src.data.catalogs import Catalogs
from src.modules.module_login import LoginBait
from src.pages.steps.centro_ayuda.portabilidad_page import StepPortabilidad
from src.utils.helpers import enviroment_test

if __name__ == '__main__':
    enviroment_test("qa")
    catalogos = Catalogs()

    login = LoginBait()

    _, page, _, _ = login.module_login()

    portabilidad = StepPortabilidad(catalogos, page)

    portabilidad.step_portabilidad()