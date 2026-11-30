
# =====================================================
# PROYECTO: SISTEMA INTELIGENTE DE MOVILIDAD URBANA
# SIMU - PLANIFICACION DE RUTAS
# =====================================================


# 1. BASE DE CONOCIMIENTO
# Representamos una red de movilidad urbana.
# Cada conexion contiene el destino y el tiempo
# estimado de desplazamiento en minutos.

red_movilidad = {

    "Portal del Rio": [
        ("Plaza de los Almendros", 7),
        ("Campus del Norte", 12)
    ],

    "Plaza de los Almendros": [
        ("Portal del Rio", 7),
        ("Mercado Municipal", 5),
        ("Ciudadela Deportiva", 11)
    ],

    "Mercado Municipal": [
        ("Plaza de los Almendros", 5),
        ("Campus del Norte", 9),
        ("Mirador del Este", 14)
    ],

    "Campus del Norte": [
        ("Portal del Rio", 12),
        ("Mercado Municipal", 9),
        ("Ciudadela Deportiva", 6)
    ],

    "Ciudadela Deportiva": [
        ("Plaza de los Almendros", 11),
        ("Campus del Norte", 6),
        ("Mirador del Este", 8)
    ],

    "Mirador del Este": [
        ("Mercado Municipal", 14),
        ("Ciudadela Deportiva", 8)
    ]
}


# 2. MOSTRAR LA BASE DE CONOCIMIENTO

print("SISTEMA INTELIGENTE DE MOVILIDAD URBANA")
print("SIMU - PLANIFICACION DE RUTAS")
print("========================================")

print("\nPUNTOS DE MOVILIDAD REGISTRADOS:")

for punto in red_movilidad:

    print(f"\n{punto}")

    for conexion, tiempo in red_movilidad[punto]:

        print(f"  -> {conexion}: {tiempo} minutos")


print("\nTotal de puntos registrados:", len(red_movilidad))
print("\nTotal de puntos registrados:", len(red_movilidad))


# =====================================================
# 3. REGLAS LOGICAS DEL SISTEMA
# =====================================================

# Puntos urbanos que se encuentran temporalmente cerrados.

puntos_cerrados = []


# REGLA 1: Comprobar que el origen existe.

def validar_origen(origen):

    if origen not in red_movilidad:
        return False, "El punto de origen no existe."

    if origen in puntos_cerrados:
        return False, "El punto de origen esta cerrado."

    return True, "Origen valido."


# REGLA 2: Comprobar que el destino existe.

def validar_destino(destino):

    if destino not in red_movilidad:
        return False, "El punto de destino no existe."

    if destino in puntos_cerrados:
        return False, "El punto de destino esta cerrado."

    return True, "Destino valido."


# REGLA 3: Comprobar que origen y destino sean diferentes.

def validar_desplazamiento(origen, destino):

    if origen == destino:
        return False, "El origen y destino son iguales."

    return True, "Desplazamiento permitido."


# REGLA 4: Validar todas las condiciones.

def validar_solicitud(origen, destino):

    valido, mensaje = validar_origen(origen)

    if not valido:
        return False, mensaje

    valido, mensaje = validar_destino(destino)

    if not valido:
        return False, mensaje

    valido, mensaje = validar_desplazamiento(
        origen, destino
    )

    if not valido:
        return False, mensaje

    return True, "Solicitud validada correctamente."


print("\nREGLAS LOGICAS INCORPORADAS CORRECTAMENTE.")
print("\nREGLAS LOGICAS INCORPORADAS CORRECTAMENTE.")


# ==========================================
# 3. ALGORITMO DE BUSQUEDA DIJKSTRA
# ==========================================

import heapq


def dijkstra(origen, destino):

    valido, mensaje = validar_solicitud(origen, destino)

    if not valido:
        return None, None

    distancias = {
        punto: float("inf")
        for punto in red_movilidad
    }

    anteriores = {
        punto: None
        for punto in red_movilidad
    }

    distancias[origen] = 0

    cola = [(0, origen)]

    while cola:

        tiempo_actual, punto_actual = heapq.heappop(cola)

        if tiempo_actual > distancias[punto_actual]:
            continue

        if punto_actual == destino:
            break

        for vecino, tiempo in red_movilidad[punto_actual]:

            if vecino in puntos_cerrados:
                continue

            nuevo_tiempo = tiempo_actual + tiempo

            if nuevo_tiempo < distancias[vecino]:

                distancias[vecino] = nuevo_tiempo
                anteriores[vecino] = punto_actual

                heapq.heappush(
                    cola,
                    (nuevo_tiempo, vecino)
                )

    if distancias[destino] == float("inf"):
        return None, None

    ruta = []
    actual = destino

    while actual is not None:
        ruta.append(actual)
        actual = anteriores[actual]

    ruta.reverse()

    return ruta, distancias[destino]


print("\nALGORITMO DIJKSTRA INCORPORADO.")



# ==========================================
# 4. ALGORITMO DE BUSQUEDA A*
# ==========================================

import math


# Coordenadas ficticias de los seis puntos urbanos.

coordenadas = {
    "Portal del Rio": (0, 0),
    "Plaza de los Almendros": (2, 1),
    "Campus del Norte": (1, 3),
    "Mercado Municipal": (4, 2),
    "Ciudadela Deportiva": (3, 4),
    "Mirador del Este": (5, 3)
}


def heuristica(punto, destino):

    x1, y1 = coordenadas[punto]
    x2, y2 = coordenadas[destino]

    distancia = math.sqrt(
        (x2 - x1) ** 2 + (y2 - y1) ** 2
    )

    return distancia


def a_estrella(origen, destino):

    valido, mensaje = validar_solicitud(origen, destino)

    if not valido:
        return None, None

    # Factor conservador para mantener la heuristica
    # por debajo del tiempo real de cada conexion.

    factores = []

    for punto in red_movilidad:
        for vecino, tiempo in red_movilidad[punto]:

            distancia = math.sqrt(
                (coordenadas[vecino][0] - coordenadas[punto][0]) ** 2
                + (coordenadas[vecino][1] - coordenadas[punto][1]) ** 2
            )

            if distancia > 0:
                factores.append(tiempo / distancia)

    escala = min(factores) if factores else 0

    def estimacion(punto):
        return heuristica(punto, destino) * escala

    costos = {
        punto: float("inf")
        for punto in red_movilidad
    }

    anteriores = {
        punto: None
        for punto in red_movilidad
    }

    costos[origen] = 0

    contador = 0

    cola = [
        (estimacion(origen), 0, contador, origen)
    ]

    while cola:

        _, costo_actual, _, punto_actual = heapq.heappop(cola)

        if costo_actual > costos[punto_actual]:
            continue

        if punto_actual == destino:
            break

        for vecino, tiempo in red_movilidad[punto_actual]:

            if vecino in puntos_cerrados:
                continue

            nuevo_costo = costo_actual + tiempo

            if nuevo_costo < costos[vecino]:

                costos[vecino] = nuevo_costo
                anteriores[vecino] = punto_actual

                contador += 1

                heapq.heappush(
                    cola,
                    (
                        nuevo_costo + estimacion(vecino),
                        nuevo_costo,
                        contador,
                        vecino
                    )
                )

    if costos[destino] == float("inf"):
        return None, None

    ruta = []
    actual = destino

    while actual is not None:
        ruta.append(actual)
        actual = anteriores[actual]

    ruta.reverse()

    return ruta, costos[destino]


print("\nALGORITMO A* INCORPORADO.")



# ==========================================
# 5. MENU PRINCIPAL DE SIMU
# ==========================================

def iniciar_sistema():

    puntos = list(red_movilidad.keys())

    print("\n===================================")
    print(" SISTEMA INTELIGENTE SIMU")
    print(" MOVILIDAD URBANA")
    print("===================================")

    print("\nPUNTOS DISPONIBLES:")

    for numero, punto in enumerate(puntos, start=1):
        print(f"{numero}. {punto}")

    try:

        print("\nSeleccione el numero del origen:")
        opcion_origen = int(input("Origen: "))

        if opcion_origen < 1 or opcion_origen > len(puntos):
            print("Origen no valido.")
            return

        origen = puntos[opcion_origen - 1]

        print("\nSeleccione el numero del destino:")
        opcion_destino = int(input("Destino: "))

        if opcion_destino < 1 or opcion_destino > len(puntos):
            print("Destino no valido.")
            return

        destino = puntos[opcion_destino - 1]

        valido, mensaje = validar_solicitud(origen, destino)

        print("\nValidacion:", mensaje)

        if not valido:
            return

        # Ejecutar Dijkstra

        ruta_d, tiempo_d = dijkstra(origen, destino)

        # Ejecutar A*

        ruta_a, tiempo_a = a_estrella(origen, destino)

        # Mostrar resultados

        print("\n===================================")
        print("RESULTADOS DE LA BUSQUEDA")
        print("===================================")

        print("\nRESULTADO DIJKSTRA:")

        if ruta_d is not None:
            print("Ruta:", " -> ".join(ruta_d))
            print("Tiempo:", tiempo_d, "minutos")
        else:
            print("No se encontro una ruta.")

        print("\nRESULTADO A*:")

        if ruta_a is not None:
            print("Ruta:", " -> ".join(ruta_a))
            print("Tiempo:", tiempo_a, "minutos")
        else:
            print("No se encontro una ruta.")

        print("\n===================================")

        if tiempo_d is not None and tiempo_a is not None:
            if tiempo_d == tiempo_a:
                print("Ambos algoritmos encontraron el mismo tiempo.")
            else:
                print("Los tiempos encontrados son diferentes.")

        print("===================================")

    except ValueError:
        print("Debe introducir un numero valido.")


# ==========================================
# 6. INICIAR EL SISTEMA
# ==========================================

if __name__ == "__main__":
    iniciar_sistema()
