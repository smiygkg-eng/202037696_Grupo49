"""Menú principal del proyecto Lenguajes Interpretados, Grupo 49."""

import baterias
import frecuencia_inversor
import max31855
import mpu6050
import tuf2000

MODULOS = {
    "1": ("Banco de baterías", baterias.gestionar_banco_baterias),
    "2": ("Consulta de registros TUF-2000M", tuf2000.consultar_registros),
    "3": ("Consulta de registros MPU6050", mpu6050.consultar_registros_mpu),
    "4": (
        "Control de temperatura del autoclave (MAX31855)",
        max31855.controlar_autoclave,
    ),
    "5": (
        "Sincronización de frecuencia en inversores",
        frecuencia_inversor.sincronizar_frecuencia,
    ),
}


def mostrar_menu():
    """Imprime las opciones disponibles."""
    print("\n===== PROYECTO GRUPO 49 =====")
    for clave, (nombre, _) in MODULOS.items():
        print(f"{clave}. {nombre}")
    print("0. Salir")


def main():
    """Ejecuta el módulo seleccionado desde el menú."""
    while True:
        mostrar_menu()
        try:
            opcion = input("Seleccione una opción: ").strip()
        except (EOFError, KeyboardInterrupt):
            print("\nPrograma finalizado.")
            break

        if opcion == "0":
            print("Programa finalizado.")
            break

        seleccion = MODULOS.get(opcion)
        if seleccion is None:
            print("Opción inválida. Intente nuevamente.")
            continue

        try:
            seleccion[1]()
        except ValueError as error:
            print(f"Valor no válido: {error}")
        except (EOFError, KeyboardInterrupt):
            print("\nConsulta cancelada. Volviendo al menú.")


if __name__ == "__main__":
    main()
