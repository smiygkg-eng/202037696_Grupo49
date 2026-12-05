"""Escenario 1: Control de temperatura en autoclave de alimentos.

Sensor: MAX31855 (termopar con compensación de unión fría).
Autor: Javier Tapia M.

T < 115 °C           -> encender resistencia (calentar)
115 <= T <= 121 °C   -> estado estable (esterilización, mantener)
T > 121 °C           -> apagar resistencia y abrir válvula de alivio
T > 130 °C           -> umbral crítico: detener el ciclo de inmediato
"""

# --- Parámetros del proceso (°C) ---
T_MIN_ESTERILIZACION_C = 115.0
T_MAX_ESTERILIZACION_C = 121.0
T_CRITICA_C = 130.0
T_INICIAL_C = 108.0  # autoclave arrancando en frío
N_LECTURAS = 10  # muestras del ciclo de monitoreo


def leer_max31855(temperatura_actual, accion):
    """Simula la siguiente lectura del termopar según la acción aplicada."""
    if accion == "calentar":
        return temperatura_actual + 3.5
    if accion == "enfriar":
        return temperatura_actual - 4.0
    return temperatura_actual + 0.5  # deriva térmica en estado estable


def controlar_autoclave():
    """Ejecuta el ciclo de monitoreo de temperatura del autoclave."""
    temperatura = T_INICIAL_C
    parada_critica = False

    print("\nCONTROL DE TEMPERATURA DEL AUTOCLAVE (MAX31855)")
    for lectura in range(1, N_LECTURAS + 1):
        print(f"Lectura {lectura} | Temperatura: {temperatura:.1f} °C")

        # 1) Seguridad física: máxima prioridad, corta el ciclo.
        if temperatura > T_CRITICA_C:
            print("   CRÍTICO: sobrepresión térmica. Parada de emergencia.")
            parada_critica = True
            break

        # 2) Sobretemperatura controlada: enfriar.
        if temperatura > T_MAX_ESTERILIZACION_C:
            print("   Acción: resistencia OFF y válvula de alivio ABIERTA")
            accion = "enfriar"
        # 3) Ventana de esterilización: mantener.
        elif temperatura >= T_MIN_ESTERILIZACION_C:
            print("   Acción: ciclo estable, sosteniendo esterilización")
            accion = "mantener"
        # 4) Subtemperatura: calentar.
        else:
            print("   Acción: resistencia ON (calentando)")
            accion = "calentar"

        temperatura = leer_max31855(temperatura, accion)

    print("-" * 55)
    if parada_critica:
        print(f"Ciclo detenido por seguridad (T > {T_CRITICA_C:.1f} °C).")
    else:
        print(
            "Ciclo de monitoreo finalizado: "
            f"se completaron las {N_LECTURAS} lecturas."
        )
    print(f"Temperatura final registrada: {temperatura:.1f} °C")


if __name__ == "__main__":
    controlar_autoclave()
