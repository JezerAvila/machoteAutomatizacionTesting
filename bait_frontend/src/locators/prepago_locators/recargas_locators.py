class RecargasLocators:
    """Selectores para la página de recargas."""
    
    # Función estática para obtener el locator de recarga de forma dinámica
    @staticmethod
    def get_recarga_locator(cantidad: str):
        """Retorna el rol y el nombre para el botón de recarga según la cantidad.
           :param cantidad: cantidad de recarga
           :return: rol y cantidad de la recarga
        """
        if cantidad == "50":
            return ["button", "Recarga Mi Bait $50 escritorio"]
        elif cantidad == "60":
            return ["button", "Recarga Mi Bait $60 escritorio"]
        elif cantidad == "65":
            return ["button", "Recarga Mi Bait $65_Salud"]
        elif cantidad == "100":
            return ["button", "Recarga Mi Bait $100"]
        elif cantidad == "120":
            return ["button", "Recarga Mi Bait $120"]
        elif cantidad == "125":
            return ["button", "Recarga Mi Bait $125"]
        elif cantidad == "135":
            return ["button", "Recarga Mi Bait $135_Ilimitada_Salud escritorio"]
        elif cantidad == "200":
            return ["button", "Recarga Mi Bait $200"]
        elif cantidad == "230":
            return ["button", "Recarga Mi Bait $230"]
        elif cantidad == "250":
            return ["button", "Recarga Mi Bait $250_Salud"]
        elif cantidad == "299":
            return ["button", "Recarga Mi Bait $299"]
        elif cantidad == "300":
            return ["button", "Recarga Mi Bait $300"]
        elif cantidad == "349":
            return ["button", "Recarga Mi Bait $349_VIX"]
        elif cantidad == "500":
            return ["button", "Recarga Mi Bait $500"]
        elif cantidad == "649":
            return ["button", "Recarga Mi Bait $649"]
        else:
            return None

    @staticmethod
    def get_data_pay_locator(cantidad: str):
        paquete = f"${cantidad}*"
        total = f"${cantidad}.00"
        return paquete, total

    RECARGAS = ["link", "Recargas"]
    INPUT_TEL = "#telefono_recarga"
    INPUT_EMAIL = "#correo_modal_recarga"
    ALERT = "El número que ingresaste es"
    ALERT_MODAL = "#dialogModalRecharge"
    ALERT_MODAL_POS = "#dialogAlertNumberPospay"
    ALERT_NUM_INVALID = "Estimado cliente, el número"
    BTN_ACEPTAR = ["button", "Aceptar"]
    LB_TEL_INVALIDO = "Número de teléfono inválido"
    CLOSE_MODAL = "span.material-icons-round:has-text('close')"
    SIGUIENTE = ["button", "Siguiente"]









