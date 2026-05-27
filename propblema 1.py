FILAS = 5
ASIENTOS_POR_FILA = 10


def inicializar_sala():
    """Crea una matriz de FILAS x ASIENTOS_POR_FILA con todos los asientos disponibles."""
    return [[0] * ASIENTOS_POR_FILA for _ in range(FILAS)]


def mostrar_sala(sala):
    """Muestra el estado actual de la sala con filas y asientos."""
    print("\n--- Estado de la Sala ---")
    encabezado = "     " + " ".join(f"A{num:02d}" for num in range(1, ASIENTOS_POR_FILA + 1))
    print(encabezado)

    for fila_index, fila in enumerate(sala, start=1):
        estados = []
        for estado in fila:
            if estado == 0:
                estados.append("D")
            elif estado == 1:
                estados.append("V")
            else:
                estados.append("?")
        print(f"F{fila_index}:  " + "  ".join(estados))


def validar_asiento(fila, asiento):
    """Valida que la fila y el asiento esten dentro de los limites permitidos."""
    return 1 <= fila <= FILAS and 1 <= asiento <= ASIENTOS_POR_FILA


def obtener_precio(fila):
    """Devuelve el precio en pesos segun la fila del asiento."""
    if fila in (1, 2):
        return 8000
    elif fila in (3, 4):
        return 6000
    elif fila == 5:
        return 4000
    return 0


def vender_asiento(sala, fila, asiento):
    """Vende un asiento si esta disponible y devuelve el precio de venta."""
    if not validar_asiento(fila, asiento):
        return 0

    indice_fila = fila - 1
    indice_asiento = asiento - 1

    if sala[indice_fila][indice_asiento] == 0:
        sala[indice_fila][indice_asiento] = 1
        return obtener_precio(fila)

    return 0


def devolver_asiento(sala, fila, asiento):
    """Procesa una devolucion con penalidad cuando el asiento ya fue vendido."""
    if not validar_asiento(fila, asiento):
        return 0

    indice_fila = fila - 1
    indice_asiento = asiento - 1

    if sala[indice_fila][indice_asiento] != 1:
        return 0

    precio_base = obtener_precio(fila)
    penalidad = int(precio_base * 0.20)
    sala[indice_fila][indice_asiento] = 0
    return penalidad


def menu_principal():
    sala_cine = inicializar_sala()
    ingreso_neto = 0
    total_penalidades = 0

    while True:
        print("\n==============================")
        print(" Menu: Cine Full")
        print("==============================")
        print("1. Venta de Asiento")
        print("2. Devolucion de Asiento")
        print("3. Mostrar Estado de la Sala")
        print("4. Salir")

        try:
            opcion = int(input("Cual es su opcion? "))
        except ValueError:
            print("Opcion no valida. Ingrese un numero entre 1 y 4.")
            continue

        if opcion == 1:
            print("\n--- VENTA DE ENTRADAS ---")
            try:
                f = int(input("Ingrese el numero de Fila (1-5): "))
                a = int(input("Ingrese el numero de Asiento (1-10): "))
            except ValueError:
                print("Fila o Asiento deben ser numeros.")
                continue

            precio_venta = vender_asiento(sala_cine, f, a)
            if precio_venta > 0:
                ingreso_neto += precio_venta
                print(f"Venta exitosa. Asiento F{f}-A{a} vendido por {precio_venta}.")
            else:
                print(f"No se pudo vender el asiento F{f}-A{a}. Puede estar ocupado o invalido.")

        elif opcion == 2:
            print("\n--- DEVOLUCION DE ASIENTOS ---")
            try:
                f = int(input("Ingrese el numero de Fila (1-5): "))
                a = int(input("Ingrese el numero de Asiento (1-10): "))
            except ValueError:
                print("Fila o Asiento deben ser numeros.")
                continue

            penalidad = devolver_asiento(sala_cine, f, a)
            if penalidad > 0:
                total_penalidades += penalidad
                print(f"Devolucion procesada. Penalidad aplicada: {penalidad}.")
            else:
                print(f"No se pudo procesar la devolucion para F{f}-A{a}. Asegurese de que el asiento este vendido.")

        elif opcion == 3:
            mostrar_sala(sala_cine)

        elif opcion == 4:
            print("\n--- RESUMEN DEL DIA ---")
            print(f"Ingreso Total Neto: {ingreso_neto}")
            print(f"Total de Penalidades Acumuladas: {total_penalidades}")
            print("Gracias por usar el sistema!")
            break

        else:
            print("Opcion no reconocida. Seleccione 1, 2, 3 o 4.")


if __name__ == "__main__":
    menu_principal()
