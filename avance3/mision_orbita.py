# =============================================================================
# Proyecto: Sistema Integrado Misión Órbita
# Archivo: mision_orbita.py
# Curso: SOFT-01 - Principios de Programación 1
# Sección: SCV 3 / SCV6
# Integrante: Gerald Alexander Peñaranda Pereira
# Fecha: 01 diciembre 2026
# Versión: 1.0
#
# Descripción:
# Programa de consola para planificar y ejecutar misiones espaciales.
# Calcula los recursos, autoriza el lanzamiento, simula el viaje,
# registra actividades de exploración y determina el resultado del regreso
# o la supervivencia de la tripulación.
#
# Trabajo individual, componentes A-F.
# =============================================================================

COMBUSTIBLE_REQUERIDO_DIARIO = 8
COMBUSTIBLE_RESERVA = 10
OXIGENO_RESERVA = 5
OXIGENO_REQUERIDO_DIARIO = 2
ENERGIA_REQUERIDA_DIARIA = 5
PROVISIONES_CONSUMO_DIARIO = 1
ENERGIA_RESERVA = 10
PROVISIONES_RESERVA = 3
TRAMOS_VIAJES = 2
DESTINOS = (("Luna", 3), ("Marte", 5), ("Europa", 7))
RECURSOS = ("combustible", "oxígeno", "energía", "provisiones")
RECURSOS_VITALES = ("oxígeno", "energía", "provisiones")
COMBUSTIBLE = 0
OXIGENO = 1
ENERGIA = 2
PROVISIONES = 3
LIMITE_ADVERTENCIA = 10
ANALIZAR_TERRENO_ENERGIA = 8
RECOLECTAR_MUESTRA_ENERGIA = 12
RECOLECTAR_MUESTRA_PROVISIONES = 2
REALIZAR_OBSERVACION_ENERGIA = 5
PUNTOS_ANALIZAR_TERRENO = 10
PUNTOS_RECOLECTAR_MUESTRA = 20
PUNTOS_REALIZAR_OBSERVACION = 8
PUNTOS_SOBREVOLAR = 25
MIS_NUMERO = 0
MIS_NOMBRE = 1
MIS_DESTINO = 2
MIS_RESULTADO = 3
MIS_PUNTOS = 4
BIT_NUMERO = 0
BIT_ACTIVIDAD = 1
BIT_PUNTOS = 2
ACT_NOMBRE = 0
ACT_COMBUSTIBLE = 1
ACT_ENERGIA = 2
ACT_PROVISIONES = 3
ACT_PUNTOS = 4
SOBREVOLAR_COMBUSTIBLE = 15
SOBREVOLAR_ENERGIA = 3
ACTIVIDADES = (
        ("Analizar terreno", 0, ANALIZAR_TERRENO_ENERGIA, 0,
        PUNTOS_ANALIZAR_TERRENO),
        ("Recolectar muestra", 0, RECOLECTAR_MUESTRA_ENERGIA,
        RECOLECTAR_MUESTRA_PROVISIONES, PUNTOS_RECOLECTAR_MUESTRA),
        ("Realizar observación", 0, REALIZAR_OBSERVACION_ENERGIA, 0,
        PUNTOS_REALIZAR_OBSERVACION),
        ("Sobrevolar la zona", SOBREVOLAR_COMBUSTIBLE,
        SOBREVOLAR_ENERGIA, 0, PUNTOS_SOBREVOLAR))


def ejecutar_mision(numero):
    print("\n=== PLANIFICACIÓN ===")
    bitacora = []

    nombre_mision = input("Nombre de la misión: ")
    cantidad_tripulantes = int(input("Cantidad de tripulantes: "))

    mostrar_destinos()
    opcion_destino = int(input("\nSeleccione un destino: "))

    if opcion_destino < 1 or opcion_destino > len(DESTINOS):
        print("Opción de destino no válida. La misión no puede planificarse.")
        mision = [numero, nombre_mision, "Ninguno", "No planificada", 0]
    else:
        destino = DESTINOS[opcion_destino - 1]
        nombre_destino = destino[0]
        dias_viaje = destino[1]
        disponibles = leer_recursos()
        requeridos = calcular_requeridos(dias_viaje, cantidad_tripulantes)
        

        mostrar_resumen (nombre_mision,nombre_destino,dias_viaje,cantidad_tripulantes,disponibles,requeridos)
        lanzamiento_autorizado = autorizar_lanzamiento(disponibles, requeridos)
        if lanzamiento_autorizado:
            print("\nLanzamiento autorizado.")
            print("\n=== VIAJE DE IDA ===")
            disponibles = viajar_al_destino(disponibles, dias_viaje, cantidad_tripulantes)
            print(f"La nave llegó a {nombre_destino} en {dias_viaje} días.")
            mostrar_recursos(disponibles)
            bitacora = explorar(disponibles)
            puntos = calcular_puntos(bitacora)
            mostrar_resumen_exploracion(bitacora, disponibles)
            estado = regresar(disponibles, dias_viaje, cantidad_tripulantes)

        else:
            print("\nLanzamiento no autorizado. La misión debe ser revisada.")
            estado = "No autorizada"
            puntos = 0

        mision = [numero, nombre_mision, nombre_destino, estado, puntos]
    mostrar_reporte(mision, bitacora)
    return mision


def mostrar_destinos():

    print("\nDestinos disponibles:")

    for i in range(len(DESTINOS)):
        destino = DESTINOS[i]
        print(f"{i + 1}. {destino[0]} ({destino[1]} días)")


def leer_recursos():
    print("\nRecursos disponibles:")
    disponibles = []

    for recurso in RECURSOS:
        cantidad = int(input(f"Cantidad disponible de {recurso}: "))
        disponibles.append(cantidad)

    return disponibles


def calcular_requeridos(dias_viaje, tripulantes):

    combustible_ida = dias_viaje * COMBUSTIBLE_REQUERIDO_DIARIO
    combustible_regreso = dias_viaje * COMBUSTIBLE_REQUERIDO_DIARIO
    combustible_total_requerido = combustible_ida + combustible_regreso + COMBUSTIBLE_RESERVA
    oxigeno_total_requerido = dias_viaje * OXIGENO_REQUERIDO_DIARIO * TRAMOS_VIAJES * tripulantes + OXIGENO_RESERVA
    energia_total_requerida = dias_viaje * ENERGIA_REQUERIDA_DIARIA * TRAMOS_VIAJES + ENERGIA_RESERVA
    provisiones_totales_requeridas = dias_viaje * tripulantes * TRAMOS_VIAJES + PROVISIONES_RESERVA

    requeridos = [combustible_total_requerido, oxigeno_total_requerido, energia_total_requerida, provisiones_totales_requeridas]

    return requeridos


def mostrar_resumen(nombre_mision, nombre_destino, dias_viaje,
                    tripulantes, disponibles, requeridos):
    print("\nResumen de la misión:")
    print(f"Misión: {nombre_mision}")
    print(f"Destino: {nombre_destino}")
    print(f"Duración del viaje de ida: {dias_viaje} días")
    print(f"Tripulantes: {tripulantes}")
    print("\nRecursos disponibles y requeridos:")

    for i in range(len(RECURSOS)):
        nombre_recurso = RECURSOS[i].capitalize()
        print(
            f"{nombre_recurso}: disponible {disponibles[i]} | "
            f"requerido {requeridos[i]}"
        )

    margen_combustible = (
        disponibles[COMBUSTIBLE] - requeridos[COMBUSTIBLE]
    )
    print(f"\nMargen adicional de combustible: {margen_combustible} unidades")

    if margen_combustible < LIMITE_ADVERTENCIA:
        print("Advertencia: el margen adicional de combustible es bajo.")


def autorizar_lanzamiento(disponible,requerido):

    autorizar_lanzamiento = True

    for i in range(len(disponible)):
        if disponible[i] < requerido[i]:
            autorizar_lanzamiento = False

    return autorizar_lanzamiento  


def calcular_consumo_diario(tripulantes):

    consumo = [COMBUSTIBLE_REQUERIDO_DIARIO,OXIGENO_REQUERIDO_DIARIO * tripulantes,ENERGIA_REQUERIDA_DIARIA,PROVISIONES_CONSUMO_DIARIO * tripulantes ]   
    return consumo 


def recursos_alcanzan(recursos, consumo):
    alcanzan = True
    for i in range(len(RECURSOS)):
        if recursos[i] < consumo[i]:
            alcanzan = False
    return alcanzan


def viajar_al_destino(recursos, dias_viaje, tripulantes):
    consumo = calcular_consumo_diario(tripulantes)
    for i in range (len(RECURSOS)):
        recursos [i] = recursos [i] - consumo [i] * dias_viaje
    return recursos


def mostrar_recursos(recursos):
    print("\nRecursos restantes:")
    for i in range(len(RECURSOS)):
        nombre_recurso = RECURSOS[i].capitalize()
        print(f"- {nombre_recurso}: {recursos[i]} unidades")


def mostrar_menu_actividades():
    for i in range(len(ACTIVIDADES)):
        actividad = ACTIVIDADES[i]
        print(f"{i + 1}. {actividad[ACT_NOMBRE]}")
    print(f"{len(ACTIVIDADES) + 1}. Finalizar exploración")


def explorar(recursos):
    print("\n=== EXPLORACIÓN ===")
    bitacora = []
    exploracion_activa = True

    while exploracion_activa:
        mostrar_menu_actividades()
        opcion = int(input("\nSeleccione una actividad: "))

        if opcion == len(ACTIVIDADES) + 1:
            print("Exploración finalizada por la tripulación.")
            exploracion_activa = False

        elif opcion >= 1 and opcion <= len(ACTIVIDADES):
            actividad = ACTIVIDADES[opcion - 1]

            if (recursos[COMBUSTIBLE] >= actividad[ACT_COMBUSTIBLE]
                    and recursos[ENERGIA] >= actividad[ACT_ENERGIA]
                    and recursos[PROVISIONES] >= actividad[ACT_PROVISIONES]):
                recursos[COMBUSTIBLE] -= actividad[ACT_COMBUSTIBLE]
                recursos[ENERGIA] -= actividad[ACT_ENERGIA]
                recursos[PROVISIONES] -= actividad[ACT_PROVISIONES]

                fila = [len(bitacora) + 1,
                        actividad[ACT_NOMBRE],
                        actividad[ACT_PUNTOS]]
                bitacora.append(fila)

                print(f"Actividad realizada: {actividad[ACT_NOMBRE]}. "
                      f"Puntos obtenidos: {actividad[ACT_PUNTOS]}")
            else:
                print("Recursos insuficientes para realizar la actividad. "
                      "La exploración finaliza.")
                exploracion_activa = False

        else:
            print("Opción no válida.")

    return bitacora


def calcular_puntos(bitacora):
    puntos = 0
    for actividad in bitacora:
        puntos = puntos + actividad[BIT_PUNTOS]
    return puntos


def contar_actividad(bitacora, nombre_actividad):
    cantidad = 0
    for actividad in bitacora:
        if actividad[BIT_ACTIVIDAD] == nombre_actividad:
            cantidad = cantidad + 1
    return cantidad


def mostrar_resumen_exploracion(bitacora, recursos):
    print(f"Actividades realizadas: {len(bitacora)}")
    muestras = contar_actividad(bitacora, "Recolectar muestra")
    print(f"Muestras recolectadas: {muestras}")
    puntos = calcular_puntos(bitacora)
    print(f"Puntos científicos: {puntos}")
    mostrar_recursos(recursos)


def puede_regresar(recursos, dias_viaje):
    combustible_necesario = dias_viaje * COMBUSTIBLE_REQUERIDO_DIARIO
    puede = recursos[COMBUSTIBLE] >= combustible_necesario
    return puede


def calcular_supervivencia(recursos, tripulantes):
    dias_por_recurso = []
    dias_oxigeno = recursos[OXIGENO] // (
        tripulantes * OXIGENO_REQUERIDO_DIARIO
    )
    dias_energia = recursos[ENERGIA] // ENERGIA_REQUERIDA_DIARIA
    dias_provisiones = recursos[PROVISIONES] // (
        tripulantes * PROVISIONES_CONSUMO_DIARIO
    )

    dias_por_recurso.append(dias_oxigeno)
    dias_por_recurso.append(dias_energia)
    dias_por_recurso.append(dias_provisiones)
    return dias_por_recurso


def obtener_limitantes(dias_por_recurso, minimo):
    limitantes = []
    for i in range(len(dias_por_recurso)):
        if dias_por_recurso[i] == minimo:
            limitantes.append(RECURSOS_VITALES[i])
    return limitantes


def regresar(recursos, dias_viaje, tripulantes):
    consumo = calcular_consumo_diario(tripulantes)

    if puede_regresar(recursos, dias_viaje):
        dias_completados = simular_trayecto(
            recursos, dias_viaje, tripulantes
        )

        if dias_completados == dias_viaje:
            print("La tripulación regresó exitosamente a la Tierra.")
            mostrar_recursos(recursos)
            estado = "Regreso exitoso"
        else:
            print(
                f"El regreso se interrumpió en el día "
                f"{dias_completados + 1}."
            )

            for i in range(len(RECURSOS)):
                if recursos[i] < consumo[i]:
                    print(f"Recurso insuficiente: {RECURSOS[i]}")

            print("La tripulación no completó el regreso.")
            estado = "Regreso interrumpido"

    else:
        print("La tripulación quedó varada en el destino.")
        dias_por_recurso = calcular_supervivencia(recursos, tripulantes)

        for i in range(len(RECURSOS_VITALES)):
            print(f"Días por {RECURSOS_VITALES[i]}: {dias_por_recurso[i]}")

        minimo = min(dias_por_recurso)
        limitantes = obtener_limitantes(dias_por_recurso, minimo)
        texto_limitantes = ", ".join(limitantes)

        print(f"Supervivencia estimada: {minimo} días")
        print(f"Recurso(s) limitante(s): {texto_limitantes}")
        estado = "Tripulación varada"

    return estado


def simular_trayecto(recursos, dias, tripulantes):

    consumo = calcular_consumo_diario(tripulantes)
    dias_completados = 0
    trayecto_activo = True

    while dias_completados < dias and trayecto_activo:
        if recursos_alcanzan(recursos, consumo):
            for i in range(len(RECURSOS)):
                recursos[i] = recursos[i] - consumo[i]

            dias_completados = dias_completados + 1
            print(
                f"Día {dias_completados} | "
                f"Combustible: {recursos[COMBUSTIBLE]} | "
                f"Oxígeno: {recursos[OXIGENO]} | "
                f"Energía: {recursos[ENERGIA]} | "
                f"Provisiones: {recursos[PROVISIONES]}"
            )
        else:
            trayecto_activo = False

    return dias_completados


def obtener_puntos_actividad(actividad):
    return actividad[BIT_PUNTOS]


def ordenar_bitacora(bitacora):
    bitacora_ordenada = sorted(bitacora, key=obtener_puntos_actividad, reverse=True)
    return bitacora_ordenada


def mostrar_reporte(mision, bitacora):
    print("\n=== REPORTE FINAL ===")
    print(f"Misión: {mision[MIS_NOMBRE]}")
    print(f"Destino: {mision[MIS_DESTINO]}")
    print(f"Resultado: {mision[MIS_RESULTADO]}")
    print(f"Puntos científicos: {mision[MIS_PUNTOS]}")
    print("\nBitácora de exploración (de mayor a menor puntaje):")

    if not bitacora:
        print("Sin actividades registradas.")
    else:
        bitacora_ordenada = ordenar_bitacora(bitacora)
        for actividad in bitacora_ordenada:
            print(f"#{actividad[BIT_NUMERO]} {actividad[BIT_ACTIVIDAD]} - {actividad[BIT_PUNTOS]} puntos")


def linea_mision(mision):
    return f"#{mision[MIS_NUMERO]} {mision[MIS_NOMBRE]} | {mision[MIS_DESTINO]} | {mision[MIS_RESULTADO]} | {mision[MIS_PUNTOS]} puntos"


def obtener_puntos_mision(mision):
    return mision[MIS_PUNTOS]


def ordenar_historial(historial):
    historial_ordenado = sorted(historial, key=obtener_puntos_mision, reverse=True)
    return historial_ordenado


def mostrar_historial(historial):
    print("\n=== HISTORIAL DE MISIONES ===")

    if not historial:
        print("No hay misiones registradas.")
    else:
        historial_ordenado = ordenar_historial(historial)
        for mision in historial_ordenado:
            print(linea_mision(mision))


def main():
    historial = []
    menu_activo = True

    while menu_activo:
        mostrar_menu_principal()

        opcion = input("\nSeleccione una opción: ")

        if opcion == "1":
            resultado = ejecutar_mision(len(historial) + 1)
            if resultado is not None:
                historial.append(resultado)

        elif opcion == "2":
            mostrar_historial(historial)

        elif opcion == "3":
            print("Fin del sistema Misión Órbita.")
            menu_activo = False
        else:
            print("Opción no válida.")


def mostrar_menu_principal():
    print("\n===== MISIÓN ÓRBITA =====")
    print("1. Planificar y ejecutar una misión")
    print("2. Ver historial de misiones")
    print("3. Salir")

main()
