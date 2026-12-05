"""Escenario 2: Consulta segura del mapa de registros del sensor MPU6050.

Diccionario anidado con un ciclo de consulta acotado. El método .get()
evita que una dirección inexistente interrumpa la ejecución.
Autor: Javier Tapia M.
"""

MAX_CONSULTAS = 5  # cota del ciclo: evita un ciclo infinito

REGISTRO_MPU = {
    "0x3B": {
        "register_name": "ACCEL_XOUT_H",
        "bit_mask": 0xFF,
        "sampling_rate": 1000,
    },
    "0x3D": {
        "register_name": "ACCEL_YOUT_H",
        "bit_mask": 0xE0,
        "sampling_rate": 1000,
    },
    "0x6B": {
        "register_name": "PWR_MGMT_1",
        "bit_mask": 0x40,
        "sampling_rate": 100,
    },
}


def normalizar_direccion(texto):
    """Escribe la dirección como 0xHH sin importar mayúsculas."""
    texto = texto.strip()
    if texto.lower().startswith("0x"):
        return "0x" + texto[2:].upper()
    return texto


def consultar_registros_mpu():
    """Ejecuta el ciclo acotado de consulta sobre el mapa de registros."""
    print("\nCONSULTA DE REGISTROS MPU6050")
    print("Direcciones: 0x3B, 0x3D, 0x6B")
    print("Escriba 'salir' para terminar.")

    for intento in range(1, MAX_CONSULTAS + 1):
        entrada = input(
            f"\nConsulta {intento}/{MAX_CONSULTAS}. "
            "Ingrese la dirección hexadecimal (ej. 0x3B): "
        )
        if entrada.strip().lower() == "salir":
            print("Programa finalizado por el usuario.")
            break

        clave = normalizar_direccion(entrada)
        registro = REGISTRO_MPU.get(clave)

        print("-" * 48)
        if registro is not None:
            print(f"Registro {clave} encontrado")
            print(f"register_name: {registro['register_name']}")
            print(f"bit_mask: {hex(registro['bit_mask'])}")
            print(f"sampling_rate: {registro['sampling_rate']} Hz")
        else:
            print(f"ERROR: '{clave}' no existe en el mapa de registros.")
        print("-" * 48)
    else:
        print(f"\nSe alcanzó el límite de {MAX_CONSULTAS} consultas.")


if __name__ == "__main__":
    consultar_registros_mpu()
