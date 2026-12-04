def mostrarMenu():
    print("""
    ========== MENÚ PRINCIPAL ==========
    1. Registrar socio
    2. Buscar socio
    3. Eliminar socio
    4. Actualizar socios VIP
    5. Mostrar socios
    6. Salir
    =====================================""")

def leerOpcion():
    opcionValida = False
    while opcionValida == False:
        try:
            opcionMenu = int(input("Ingrese una opción: "))

            if opcionMenu >= 1 and opcionMenu <= 6:
                opcionValida = True
            else:
                print("¡Opción inválida! Ingrese un número entre 1 y 6.")
        except:
            print("¡Opción inválida! Ingrese un número entre 1 y 6.")
    return opcionMenu


def validarCodigo(codigoSocio):
    tieneNumero = False
    posicionCaracter = 0
    while posicionCaracter < len(codigoSocio):
        if codigoSocio[posicionCaracter].isdigit():
            tieneNumero = True
        posicionCaracter += 1
    if len(codigoSocio) >= 6 and " " not in codigoSocio and tieneNumero:
        return True
    return False


def validarNombre(nombreSocio):
    if nombreSocio.strip() == "":
        return False
    return True


def validarPlan(planSocio):
    planSocio = planSocio.upper()
    if planSocio == "A" or planSocio == "B" or planSocio == "C":
        return True
    return False


def validarMeses(mesesContratados):
    if mesesContratados >= 1 and mesesContratados <= 12:
        return True
    return False


def calcularTotal(planSocio, mesesContratados):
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
    return totalPagar

def buscarSocio(listaSocios, codigoSocio):

    posicionSocio = 0

    while posicionSocio < len(listaSocios):
        if listaSocios[posicionSocio]["codigo"].lower() == codigoSocio.lower():
            return posicionSocio
        posicionSocio += 1
    return -1


def registrarSocio(listaSocios):

    codigoValido = False

    while codigoValido == False:
        codigoSocio = input("Ingrese código del socio: ")
        if validarCodigo(codigoSocio):
            codigoValido = True
        else:
            print("¡Código inválido! Debe tener al menos 6 caracteres, sin espacios y al menos un número.")

    if buscarSocio(listaSocios, codigoSocio) != -1:
        print(f"El código '{codigoSocio}' ya se encuentra registrado.")
        return

    nombreValido = False

    while nombreValido == False:
        nombreSocio = input("Ingrese nombre del socio: ")
        if validarNombre(nombreSocio):
            nombreValido = True
        else:
            print("¡Nombre inválido! No puede estar vacío.")

    planValido = False

    while planValido == False:
        planSocio = input("Ingrese plan (A, B o C): ").upper()
        if validarPlan(planSocio):
            planValido = True
        else:
            print("¡Plan inválido! Ingrese A, B o C.")

    mesesValidos = False

    while mesesValidos == False:

        try:
            mesesContratados = int(input("Ingrese meses a contratar (1 a 12): "))
            if validarMeses(mesesContratados):
                mesesValidos = True
            else:
                print("¡Error! Ingrese un número entero entre 1 y 12.")
        except:
            print("¡Error! Ingrese un número entero entre 1 y 12.")

    totalPagar = calcularTotal(planSocio, mesesContratados)

    socioNuevo = {
        "codigo": codigoSocio,
        "nombre": nombreSocio,
        "plan": planSocio,
        "meses": mesesContratados,
        "total": totalPagar,
        "vip": False
    }

    listaSocios.append(socioNuevo)

    print(f"Socio registrado con éxito. Total a pagar: ${totalPagar}")


def actualizarVip(listaSocios):

    for socioRegistrado in listaSocios:
        if socioRegistrado["total"] >= 150000:
            socioRegistrado["vip"] = True
        else:
            socioRegistrado["vip"] = False
    print("Estado VIP actualizado.")


def mostrarSocios(listaSocios):

    if len(listaSocios) == 0:
        print("No hay socios registrados.")
        return

    actualizarVip(listaSocios)

    print("=== LISTA DE SOCIOS ===")

    for socioRegistrado in listaSocios:
        if socioRegistrado["vip"]:
            estadoSocio = "VIP"
        else:
            estadoSocio = "REGULAR"

        print(f"Código: {socioRegistrado['codigo']}")
        print(f"Nombre: {socioRegistrado['nombre']}")
        print(f"Plan: {socioRegistrado['plan']}")
        print(f"Meses: {socioRegistrado['meses']}")
        print(f"Total pagado: ${socioRegistrado['total']}")
        print(f"Estado: {estadoSocio}")
        print("*" * 40)


listaSocios = []

print("¡Bienvenido al sistema de gestión de socios del Centro Deportivo Activa!")

opcionMenu = 0

while opcionMenu != 6:
    mostrarMenu()
    opcionMenu = leerOpcion()
    match opcionMenu:
        case 1:
            registrarSocio(listaSocios)
        case 2:
            codigoBusqueda = input("Ingrese código a buscar: ")
            posicionSocio = buscarSocio(listaSocios, codigoBusqueda)
            if posicionSocio == -1:
                print(f"El socio con código '{codigoBusqueda}' no se encuentra registrado.")
            else:
                socioEncontrado = listaSocios[posicionSocio]

                print(f"Socio encontrado en la posición {posicionSocio}:")
                print(
                    f"Código: {socioEncontrado['codigo']} | "
                    f"Nombre: {socioEncontrado['nombre']} | "
                    f"Plan: {socioEncontrado['plan']} | "
                    f"Meses: {socioEncontrado['meses']} | "
                    f"Total: ${socioEncontrado['total']}"
                )
        case 3:
            codigoEliminar = input("Ingrese código del socio a eliminar: ")
            posicionSocio = buscarSocio(listaSocios, codigoEliminar)
            if posicionSocio == -1:
                print(f"El socio con código '{codigoEliminar}' no se encuentra registrado.")
            else:
                listaSocios.pop(posicionSocio)
                print("Socio eliminado correctamente.")
        case 4:
            actualizarVip(listaSocios)
        case 5:
            mostrarSocios(listaSocios)
        case 6:
            print("¡Gracias por preferir el Centro Deportivo Activa. Vuelva pronto!")