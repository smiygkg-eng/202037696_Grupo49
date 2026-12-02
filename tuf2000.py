REGISTROS = {
    "0x01": {
        "unit": "m3/h",
        "multiplier": 0.1,
        "modbus_type": "Holding"
    },
    "0x03": {
        "unit": "m/s",
        "multiplier": 0.01,
        "modbus_type": "Input"
    },
    "0x09": {
        "unit": "m3",
        "multiplier": 1.0,
        "modbus_type": "Holding"
    }
}
# Nombres correspondientes a las claves del escenario académico
NOMBRES = {
    "caudal instantáneo": "0x01",
    "velocidad del fluido": "0x03",
    "totalizador positivo": "0x09"
}


def main():
    max_consultas = 5

    print("CONSULTA DE REGISTROS TUF-2000M")
    print("Direcciones: 0x01, 0x03, 0x09")
    print("Nombres: Caudal instantáneo, Velocidad del fluido,")
    print("         Totalizador positivo")
    print("Escriba 'salir' para terminar.")

    for intento in range(1, max_consultas + 1):
        consulta = input(
            f"\nConsulta {intento}/{max_consultas}. "
            "Ingrese dirección o nombre: "
        ).strip().lower()

        if consulta == "salir":
            print("Programa finalizado por el usuario.")
            break

        direccion = NOMBRES.get(consulta, consulta)
        registro = REGISTROS.get(direccion)

        if registro is None:
            print(
                "Registro no encontrado. Verifique la dirección o el nombre."
            )
        else:
            print(f"Registro: {direccion}")
            print(f"Unidad: {registro.get('unit')}")
            print(f"Multiplicador: {registro.get('multiplier')}")
            print(f"Tipo Modbus: {registro.get('modbus_type')}")
    else:
        print("\nSe alcanzó el límite de 5 consultas.")


if __name__ == "__main__":
    main()
