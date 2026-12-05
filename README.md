# Lenguajes Interpretados · Grupo 49

Ejecute el menú con Python 3 desde este directorio:

```text
python main.py
```

| Opción | Módulo | Pruebas sugeridas |
| --- | --- | --- |
| 1 | `baterias.py`: banco de baterías (Tarea 2) | 24.5 V recorre la simulación; 31 V comprueba la parada por sobretensión. |
| 2 | `tuf2000.py`: registros TUF-2000M (Tarea 3) | 0x01, «caudal instantáneo» (con o sin tilde), una dirección inexistente, «salir» y cinco consultas para ver el límite. |
| 3 | `mpu6050.py`: registros MPU6050 | 0x3B o 0x3b, 0x6B, una dirección inexistente, «salir» y cinco consultas. |
| 4 | `max31855.py`: control del autoclave | Sin entrada: simula 10 lecturas del termopar desde 108 °C. |
| 5 | `frecuencia_inversor.py`: frecuencia de inversores | Sin entrada: valida 4000 lecturas, mide el tiempo de CPU y prueba la alerta. |

Cada módulo también se puede ejecutar por separado, por ejemplo `python mpu6050.py`.
Las pruebas son simuladas: no hay conexión con equipos ni con un bus Modbus o I2C.

Para verificar el estilo PEP 8:

```text
python -m pip install flake8
python -m flake8 .
```
