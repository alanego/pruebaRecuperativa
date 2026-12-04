cantidadCotizaciones = 0
esValido = False

while esValido == False:
    try:
        cantidadCotizaciones = int(input("Ingrese cantidad de cotizaciones: "))
        if cantidadCotizaciones > 0:
            esValido = True
        else:
            print("¡Error! Ingrese un número entero positivo.")
    except:
        print("¡Error! Ingrese un número entero positivo.")

cantidadVip = 0
cantidadRegulares = 0
montoTotalCotizado = 0
numeroCotizacion = 1

while numeroCotizacion <= cantidadCotizaciones:
    print(f"--- Cotización {numeroCotizacion} ---")
    codigoValido = False
    while codigoValido == False:
        codigoSocio = input("Ingrese código del socio: ")
        tieneNumero = False
        posicionCaracter = 0

        while posicionCaracter < len(codigoSocio):
            if codigoSocio[posicionCaracter].isdigit():
                tieneNumero = True
            posicionCaracter += 1
        if len(codigoSocio) >= 6 and " " not in codigoSocio and tieneNumero:
            codigoValido = True
        else:
            print("¡Código inválido! Debe tener al menos 6 caracteres, sin espacios y al menos un número.")
    planValido = False

    while planValido == False:
        planSocio = input("Ingrese plan (A, B o C): ").upper()
        if planSocio == "A" or planSocio == "B" or planSocio == "C":
            planValido = True
        else:
            print("¡Plan inválido! Ingrese A, B o C.")
    mesesValidos = False
    while mesesValidos == False:
        try:
            mesesContratados = int(input("Ingrese meses a contratar (1 a 12): "))
            if mesesContratados >= 1 and mesesContratados <= 12:
                mesesValidos = True
            else:
                print("¡Error! Ingrese un número entero entre 1 y 12.")
        except:
            print("¡Error! Ingrese un número entero entre 1 y 12.")

    if planSocio == "A":
        valorMensual = 40000
    elif planSocio == "B":
        valorMensual = 32000
    else:
        valorMensual = 25000
    subtotal = valorMensual * mesesContratados
    porcentajeDescuento = 0

    if mesesContratados >= 6:
        if planSocio == "A" or planSocio == "B":
            porcentajeDescuento = 20
        else:
            porcentajeDescuento = 12
    elif mesesContratados >= 3:
        if planSocio == "A" or planSocio == "B":
            porcentajeDescuento = 10
        else:
            porcentajeDescuento = 5

    descuento = subtotal * porcentajeDescuento // 100

    if planSocio == "A":
        matricula = 0
    else:
        matricula = 10000

    totalPagar = subtotal - descuento + matricula

    if totalPagar >= 150000:
        tipoSocio = "VIP"
        cantidadVip += 1
    else:
        tipoSocio = "Regular"
        cantidadRegulares += 1

    montoTotalCotizado += totalPagar

    print(f"Total a pagar: ${totalPagar} - Socio {tipoSocio}")

    numeroCotizacion += 1

print("=== RESUMEN DE COTIZACIONES ===")
print(f"Socios VIP: {cantidadVip}")
print(f"Socios regulares: {cantidadRegulares}")
print(f"Monto total cotizado: ${montoTotalCotizado}")