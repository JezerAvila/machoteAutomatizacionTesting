import logging
import time

from src.data.catalogs import Catalogs
from src.modules.module_login import LoginBait
from src.modules.module_recargas import RecargasBait


class DemoBait:

    def __init__(self):
        self.catalogos = Catalogs()
        self.catalogos.create_logs()
        self.login = LoginBait()
        self.recargas = RecargasBait()

        self.results = []
        self.suma_total = {"exito": 0, "fallo": 0}

    def acumular_total(self, suma_total, parcial):
        """Suma los valores de éxito y fallo a self.suma_total"""
        suma_total["exito"] += parcial.get("exito", 0)
        suma_total["fallo"] += parcial.get("fallo", 0)

    def demo_completo_bait(self):
        logging.info("\tSe hace la demo de bait\n")
        try:
            logging.info("Se ejecuta el modulo de login\n")
            _, total, function_results = self.login.module_login()
            self.results.extend(function_results)
            self.acumular_total(self.suma_total, total)
            time.sleep(1)

            logging.info("\tSe hace el modulo de recargas\n")
            _, total, function_results = self.recargas.module_recharge()
            self.results.extend(function_results)
            self.acumular_total(self.suma_total, total)
            time.sleep(1)

            logging.info("\tSe genera el reporte HTML\n")
            self.catalogos.reporthtml(self.results, self.suma_total)
        except Exception as e:
            logging.info(f"Error en la demo de bait {e}")