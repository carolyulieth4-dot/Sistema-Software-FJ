# Software FJ – Sistema Integral de Gestión de Clientes, Servicios y Reservas

Proyecto académico desarrollado en Python, sin bases de datos. La información se administra mediante objetos y listas internas. El archivo `logs/sistema.log` registra eventos y errores.

## Requisitos
- Python 3.10 o superior.
- No requiere instalar librerías externas.

## Ejecución
Desde la terminal, ubicarse en la carpeta del proyecto y ejecutar:

```bash
python main.py
```

## Estructura
- `entidad.py`: clase abstracta general.
- `cliente.py`: cliente con encapsulación y validaciones.
- `servicio.py`: clase abstracta Servicio y cálculo de costos.
- `reserva_salas.py`: servicio especializado de salas.
- `alquiler_equipos.py`: servicio especializado de equipos.
- `asesoria.py`: servicio especializado de asesorías.
- `reserva.py`: creación, confirmación, cancelación y procesamiento de reservas.
- `excepciones.py`: excepciones personalizadas.
- `gestor_logs.py`: configuración del registro de eventos y errores.
- `main.py`: ejecución de diez operaciones demostrativas.
- `logs/sistema.log`: archivo generado automáticamente al ejecutar el programa.

## Conceptos aplicados
Abstracción, herencia, polimorfismo, encapsulación, listas, validaciones, excepciones personalizadas, bloques try/except/else/finally y encadenamiento de excepciones.

## Nota sobre métodos sobrecargados
Python no implementa sobrecarga tradicional de métodos por firma como otros lenguajes. En este proyecto se simulan variantes mediante parámetros opcionales y argumentos adicionales, por ejemplo `calcular_costo(duracion)`, `calcular_costo(duracion, impuesto)` y `calcular_costo(duracion, impuesto, descuento)`.
