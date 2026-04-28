class PagosConektaLocators:
    """Locarlizadores de conekta."""

    # conekta
    DATA_PAY = 'iframe[name^="__zoid__conekta"]'
    NUM_CARD = "Número de tarjeta"
    EXPIRATION = ["textbox", "Expiración"]
    CVV = ["spinbutton", "CVV"]
    NAME_USER_CARD = ["textbox", "Nombre en la tarjeta"]
    VER_DATALLES = ["button", "Ver Detalles"]
    BTN_PAGAR_AHORA = ["button", "Pagar ahora"]
    CB_TYC = ["checkbox", "He leído, entiendo y"]
    CB_INF = ["checkbox", "Deseo recibir información por"]
    CB_CARGO_RECURRENTE = ["checkbox", "Quiero que sea un cargo"]
    ALERTA_PAGO = "Tu recarga está en proceso,"


class PagosPayPalLocators:

    #paypal
    DATA_PAY_PAL = "iframe[src*='paypal']"