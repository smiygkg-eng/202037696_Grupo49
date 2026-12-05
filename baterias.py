"""Escenario 5: Gestión de voltaje en banco de baterías.

Simulación académica: no controla dispositivos físicos.
Los valores superiores a 26 V exceden el límite del sensor INA219.
"""

VOLTAJE_DESCARGA = 21.0
VOLTAJE_FLOTACION_MAX = 27.5
VOLTAJE_SOBRETENSION = 30.0
MAX_ITERACIONES = 20


def leer_voltaje_inicial():
    """Pide el voltaje inicial y acepta coma o punto decimal."""
    texto = input("Ingrese el voltaje inicial en V (ejemplo: 24.5): ")
    try:
        voltaje = float(texto.strip().replace(",", "."))
    except ValueError:
        raise ValueError("ingrese un voltaje numérico") from None
    if not 0 <= voltaje < float("inf"):
        raise ValueError("el voltaje debe ser un número finito y >= 0")
    return voltaje


def gestionar_banco_baterias():
    """Simula la gestión del voltaje del banco de baterías."""
    monitoreo_activo = True
    contador = 0
    voltaje = leer_voltaje_inicial()

    while monitoreo_activo and contador < MAX_ITERACIONES:
        contador += 1
        print(f"\nLectura {contador}: {voltaje:.2f} V")

        if voltaje > VOLTAJE_SOBRETENSION:
            print("PELIGRO: Sobretensión extrema. Fusible abierto (simulado).")
            monitoreo_activo = False
        elif voltaje < VOLTAJE_DESCARGA:
            print("Protección: Desconexión de carga por descarga")
            voltaje += 1.0
        elif voltaje <= VOLTAJE_FLOTACION_MAX:
            print("Protección: Sistema operativo en flotación")
            voltaje += 0.2
        else:
            print("Protección: Disipador térmico activado")
            voltaje -= 1.5

        voltaje = round(voltaje, 2)

    if monitoreo_activo:
        print(
            "\nMonitoreo finalizado: "
            f"se alcanzaron las {MAX_ITERACIONES} iteraciones."
        )
    else:
        print("\nMonitoreo detenido por sobretensión.")


if __name__ == "__main__":
    gestionar_banco_baterias()
