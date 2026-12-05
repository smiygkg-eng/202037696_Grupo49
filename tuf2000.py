"""Consulta académica de registros del medidor TUF-2000M."""

import unicodedata

MAX_CONSULTAS = 5

REGISTROS = {
    "0x01": {
        "unit": "m3/h",
        "multiplier": 0.1,
        "modbus_type": "Holding",
    },
    "0x03": {
        "unit": "m/s",
        "multiplier": 0.01,
        "modbus_type": "Input",
    },
    "0x09": {
        "unit": "m3",
        "multiplier": 1.0,
        "modbus_type": "Holding",
    },
}

# Nombres escritos sin tildes: la consulta se normaliza antes de buscar.
NOMBRES = {
    "caudal instantaneo": "0x01",
    "velocidad del fluido": "0x03",
    "totalizador positivo": "0x09",
}


def normalizar_texto(texto):
    """Devuelve el texto en minúsculas, sin tildes ni espacios extremos."""
    descompuesto = unicodedata.normalize("NFD", texto.strip().lower())
    return "".join(
        caracter for caracter in descompuesto
        if unicodedata.category(caracter) != "Mn"
    )


def consultar_registros():
    """Permite consultar los registros disponibles."""
    print("\nCONSULTA DE REGISTROS TUF-2000M")
    print("Direcciones: 0x01, 0x03, 0x09")
    print("Nombres: Caudal instantáneo, Velocidad del fluido,")
    print("         Totalizador positivo")
    print("Escriba 'salir' para terminar.")

    for intento in range(1, MAX_CONSULTAS + 1):
        consulta = normalizar_texto(input(
            f"\nConsulta {intento}/{MAX_CONSULTAS}. "
            "Ingrese dirección o nombre: "
        ))

        if consulta == "salir":
            print("Programa finalizado por el usuario.")
            break

        direccion = NOMBRES.get(consulta, consulta)
        registro = REGISTROS.get(direccion)

        if registro is None:
            print(
                "Registro no encontrado. "
                "Verifique la dirección o el nombre."
            )
        else:
            print(f"Registro: {direccion}")
            print(f"Unidad: {registro['unit']}")
            print(f"Multiplicador: {registro['multiplier']}")
            print(f"Tipo Modbus: {registro['modbus_type']}")
    else:
        print(f"\nSe alcanzó el límite de {MAX_CONSULTAS} consultas.")


if __name__ == "__main__":
    consultar_registros()
