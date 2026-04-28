class MenuLocators:

    #menus clickeables
    BTN_PLAN = ["button", "Paga tu Plan Bait"]
    RECARGAS = ["link", "Recargas"]
    ASOCIADOS = ["link", "Asociados"]
    BTN_CLOSE = ["button", "close"]
    EMPRESARIAL = ["link", "Empresarial"]
    INICIAR_SESION = ["link", "Iniciar Sesión"]


    #menu desplegable

    MENU = ["button", "Menú"]
    BTN_PREPAGO = ["button", "Telefonía Prepago arrow_right"]
    BTN_POSPAGO = ["button", "Telefonía Pospago arrow_right"]
    BTN_MI_BAIT = ["button", "Mi bait Internet arrow_right"]
    BTN_AYUDA = ["button", "Centro de Ayuda arrow_right"]
    BTN_ESIM = ["link", "E-SIM"]
    BTN_MAPA = ["link", "Mapa de cobertura"]


    #submenu prepago
    BTN_ADQUIERE_LINEA = ["button", "Adquiere tu línea"]
    BTN_CAMBIATE_BAIT = ["button", "Cámbiate a Bait"]
    BTN_RECARGAS = "button.suboption:has-text('Recargas')"
    BTN_PAQUETES =  ["button", "Paquetes"]
    BTN_PROMOCIONES = ["button", "Promociones"]
    BTN_PAQ_INT = ["button", "Paquetes Internacionales"]

    #submenu pospago
    BTN_PLANES_BAIT = ["button", "Planes Bait"]
    #BTN_PAGA_PLAN = ["button", "Paga tu Plan Bait"].first.click()

    #submenu mi bait
    BTN_INT_PORTATIL = ["button", "Internet Portátil"]
    BTN_BAIT_CASA = ["button", "Bait en Casa"]

    #submenu centro de ayuda
    #BTN_PORTABILIDAD = ["button", "Portabilidad", exact=True]
    BTN_F_PORTABILIDAD = ["button", "Finaliza tu portabilidad"]
    BTN_COMPATIBILIDADA = ["button", "Compatibilidad"]
    BTN_GESTIONA_BAIT = ["button", "Gestiona tu Bait"]
    BTN_CENTRO_ATN = ["button", "Centros de atención"]