# ESCENARIO 5: Gestión de voltaje en banco de baterías
# Simulación académica: no controla dispositivos físicos.
# Los valores superiores a 26 V exceden el límite del INA219.


def main():
    chequeo_baterias = True
    contador = 0
    max_iteraciones = 20

    voltios = float(input(
        "Ingrese el voltaje inicial en V (ejemplo: 24.5): "
    ))

    while chequeo_baterias and contador < max_iteraciones:
        contador += 1
        print(f"\nLectura {contador}: {voltios:.2f} V")

        if voltios > 30:
            print(
                "PELIGRO: Sobretensión extrema. Fusible abierto (simulado)."
            )
            chequeo_baterias = False

        elif voltios < 21:
            print("Protección: Desconexión de carga por descarga")
            voltios += 1.0

        elif voltios <= 27.5:
            print("Protección: Sistema operativo en flotación")
            voltios += 0.2

        else:
            print("Protección: Disipador térmico activado")
            voltios -= 1.5

        voltios = round(voltios, 2)

    if chequeo_baterias:
        print("\nMonitoreo finalizado: se alcanzaron las 20 iteraciones.")
    else:
        print("\nMonitoreo detenido por sobretensión.")


if __name__ == "__main__":
    main()
