import random

from src.data.catalogs import Catalogs
from src.pages.steps.login_page import LoginPage
from src.pages.steps.open_browser import Browser
from src.pages.steps.recargas_page import RecargasPage


class RecargasBait:

    def __init__(self):

        page = Browser.get_page()

        self.catalogs = Catalogs()
        self.login = LoginPage(self.catalogs)
        self.recargas = RecargasPage(page, self.catalogs)
        self.paquetes = self.catalogs.paquetes


    def module_recharge(self):
        try:
            cantidad = random.choice(self.paquetes)
            steps = [
                ("Inicio de sesión en Bait", self.login.step_login),
                ("Recarga aleatoria", self.recargas.step_recharge),
                ("Formulario de la tarjeta conekta", self.recargas.step_form_conekta),
                ("Validacion de pago con conekta", self.recargas.step_pay_conekta)
            ]

            results = []
            function_results = []

            for name, step in steps:
                if step == self.login.step_login:
                    _, result = step()
                elif step == self.recargas.step_recharge:
                    _, result = step(cantidad=cantidad)
                elif step == self.recargas.step_form_conekta:
                    _, result = step()
                else:
                    result = step(cantidad=cantidad)

                results.append(result)
                function_results.append((name, result))

            print(f"Lo resultados son: {results}\n")

            result_cases, total, function_results = self.catalogs.success_stories(results, function_results)

            if result_cases is True:
                status_menssge = "\nSe Realiza la recarga correctamente ✅\n"
            else:
                status_menssge = "\nNo se realizo la recarga correctamente 😵\n"
            print(status_menssge)
            return status_menssge, total, function_results

        except Exception as e:
            print("Error en modulo recargas 😱", e)
            return None, None, None

