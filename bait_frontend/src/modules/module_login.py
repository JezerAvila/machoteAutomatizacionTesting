from src.data.catalogs import Catalogs
from src.pages.steps.open_browser import Browser
from src.pages.steps.login_page import LoginPage



class LoginBait:

    def __init__(self, page=None):
        # Obtener el page primero asegura que se llame enviroment_test()
        if page is None:
            page = Browser.get_page()

        self.page = page
        # Ahora los catálogos sí tendrán las variables de entorno cargadas correctamente
        self.catalogos = Catalogs()
        self.login = LoginPage(self.catalogos, self.page)

    def module_login(self):

        try:
            steps = [
                ("Inicio de sesión en Bait", self.login.step_login)
            ]

            results = []
            function_results = []

            for name, step in steps:
                _, result = step()

                results.append(result)
                function_results.append((name, result))
            print(f"Lo resultados son: {results}\n")

            result_cases, total, function_results = self.catalogos.success_stories(results, function_results)

            if result_cases is True:
                status_menssge = "\nSe Realizo el login correctamente ✅\n"
            else:
                status_menssge = "\nNo se realizo el login correctamente 😵\n"
            print(status_menssge)
            return  status_menssge, self.page, total, function_results
        except Exception as e:
            print("Error en modulo login 😱", e)
            return  None, None, None, None