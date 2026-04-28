import pytest
import logging
from src.pages.steps.recargas_page import RecargasPage

class TestRecargas:

    def test_recarga_numero_invalido_modal(self, page, catalogs):
        """TC-03: Validar alerta de número no-Bait y cierre de modal."""
        logging.info("Iniciando TC-03: Validación de Número Inválido y Cierre de Modal")
        recargas = RecargasPage(page, catalogs)
        
        # is_test=True activa el flujo de número inválido y cierre de modal corregido
        _, success = recargas.step_recharge(cantidad="50", is_test=True)
        assert success == 1, "Error: El flujo de validación de número inválido falló."

    @pytest.mark.parametrize("monto", ["50", "100"])
    def test_flujo_completo_recarga_conekta(self, page, catalogs, monto):
        """TC-04: Validar flujo de recarga completo hasta pasarela Conekta."""
        logging.info(f"Iniciando TC-04: Recarga Completa para ${monto}")
        recargas = RecargasPage(page, catalogs)
        
        # Paso 1: Selección de paquete y datos de contacto
        _, success_step = recargas.step_recharge(cantidad=monto, is_test=False)
        assert success_step == 1, f"Error en el paso inicial de recarga para ${monto}"
        
        # Paso 2 y 3: Pasarela de pago
        recargas.pagos_conekta.step_form_conekta()
        res_pago = recargas.pagos_conekta.step_pay_conekta(monto)
        assert res_pago == 1, "Error: El proceso de pago final en Conekta falló."
