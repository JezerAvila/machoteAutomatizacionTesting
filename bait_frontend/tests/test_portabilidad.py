import pytest
import logging
from src.pages.steps.centro_ayuda.portabilidad_page import StepPortabilidad

class TestPortabilidad:

    def test_proceso_portabilidad_form(self, page, catalogs):
        """TC-05: Validar navegación y llenado de formulario de portabilidad."""
        logging.info("Iniciando TC-05: Formulario de Portabilidad")
        porta = StepPortabilidad(catalogs, page)
        
        # Ejecutamos el flujo de portabilidad
        success = porta.step_portabilidad()
        assert success == 1, "Error: El proceso de portabilidad no se completó correctamente."
