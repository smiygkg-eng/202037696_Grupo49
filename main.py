"""Menú para los módulos académicos de Lenguajes Interpretados."""

import baterias
import tuf2000


def main():
    """Ejecuta el módulo seleccionado desde el menú."""
    modulos = {"1": baterias.main, "2": tuf2000.main}
    while True:
        print("\n1. Banco de baterías")
        print("2. Consulta de registros TUF-2000M")
        print("0. Salir")
        opcion = input("Seleccione una opción: ").strip()
        if opcion == "0":
            return

        modulo = modulos.get(opcion)
        if modulo is None:
            print("Opción inválida.")
            continue
        try:
            modulo()
        except ValueError:
            print("Ingrese un voltaje numérico válido.")


if __name__ == "__main__":
    main()
