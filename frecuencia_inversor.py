"""Escenario 4: Sincronización de frecuencia en inversores solares.

Valida que cada lectura de frecuencia de red (Hz) esté dentro del rango
seguro. Recorre la lista de forma iterativa en lugar de recursiva, para
eliminar el riesgo de desbordamiento de pila.
Autor: Javier Tapia M.
"""

import time

FRECUENCIA_MIN = 59.5  # Hz
FRECUENCIA_MAX = 60.5  # Hz
N_CORRIDAS = 50


def validar_frecuencia_red(frecuencias_nodo):
    """Informa cada desfase y devuelve True solo si todo está en rango."""
    es_valida = True
    for frecuencia_actual in frecuencias_nodo:
        if not FRECUENCIA_MIN <= frecuencia_actual <= FRECUENCIA_MAX:
            print(
                "DESFASE DETECTADO EN EL INVERSOR SOLAR: "
                f"{frecuencia_actual:.2f} Hz"
            )
            es_valida = False
    return es_valida


def mostrar_resultado(es_valida):
    """Muestra el veredicto de una validación."""
    if es_valida:
        print("OK: todas las lecturas están en rango")
    else:
        print("FALLA: hay lecturas fuera de rango")


def sincronizar_frecuencia():
    """Valida un historial simulado, mide su tiempo y prueba la alerta."""
    historial_frecuencias = [60.1, 59.9, 60.0, 59.6, 60.4] * 800

    resultado = True
    inicio = time.perf_counter()
    for _ in range(N_CORRIDAS):
        resultado = validar_frecuencia_red(historial_frecuencias)
    fin = time.perf_counter()

    print(f"\nLecturas procesadas: {len(historial_frecuencias)}")
    mostrar_resultado(resultado)
    tiempo_us = (fin - inicio) / N_CORRIDAS * 1_000_000
    print(f"Tiempo promedio por corrida: {tiempo_us:.2f} us")

    print("\nPrueba de alerta con lecturas fuera de rango:")
    mostrar_resultado(validar_frecuencia_red([60.0, 61.2, 59.0, 60.3]))


if __name__ == "__main__":
    sincronizar_frecuencia()
