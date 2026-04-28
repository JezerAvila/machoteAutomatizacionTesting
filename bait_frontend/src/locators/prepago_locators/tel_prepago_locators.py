class TelPrepagoLocators:

    @staticmethod
    def get_sim(cantidad: str):

        if cantidad == "100":
            return ["button", "Recarga Mi Bait $100 escritorio"]
        elif cantidad == "100p":
            return ["button", "Recarga Mi Bait $100 Portabilidad escritorio"]
        elif cantidad == "200":
            return ["button", "Recarga Mi Bait $200"]
        elif cantidad == "1000":
            return ["button", "Recarga Paquete 6 meses"]
        elif cantidad == "2000":
            return ["button", "Recarga Paquete 12 meses"]
        return None

    BTN_SIM = ["button", "SIM", True]
    BTN_ESIM = ["button", "E-SIM", True]
    TEXT_ADQUIERE_SIM = ["heading", "Adquiere tu SIM"]
    TEXT_AYUDA = "p:has-text('Si necesitas ayuda con tu proceso de compra')"
    BTN_GET_SIM = ["button", "Recarga Mi Bait $100 escritorio"]
    INPUT_NOMBRE = ["textbox", "Nombre(s) de contacto *"]
    INPUT_APELLIDOS = ["textbox", "Apellido(s) de contacto *"]
    INPUT_EMAIL = ["textbox", "Correo Electrónico *"]
    INPUT_TEL_CONTACTO = ["textbox", "Teléfono de contacto *"]
    INPUT_DIRECCION = ["textbox", "Dirección *"]
    INPUT_NUM_EXT = ["textbox", "No. Exterior"]
    INPUT_NUM_INT = ["textbox", "No. Interior"]
    INPUT_CODIGO_POSTAL = ["textbox", "Código postal *"]
    INPUT_COLONIA = ["textbox", "Colonia"]
    BTN_PAGO = ["button", "Proceder al pago"]