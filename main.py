"""
Proyecto: Sistema Integral de Gestión de Clientes, Servicios y Reservas
Empresa: Software FJ
Ejecución: python main.py
"""

from cliente import Cliente
from reserva_salas import ReservaSala
from alquiler_equipos import AlquilerEquipo
from asesoria import AsesoriaEspecializada
from reserva import Reserva
from excepciones import SoftwareFJError, DatosInvalidosError
from gestor_logs import logger

class SistemaSoftwareFJ:
    """Administra listas internas de clientes, servicios y reservas."""

    def __init__(self):
        self.clientes = []
        self.servicios = []
        self.reservas = []

    def registrar_cliente(self, cliente):
        if any(c.identificador == cliente.identificador for c in self.clientes):
            raise DatosInvalidosError("Ya existe un cliente con ese identificador.")
        self.clientes.append(cliente)
        logger.info("Cliente registrado: %s", cliente.nombre)

    def agregar_servicio(self, servicio):
        if any(s.identificador == servicio.identificador for s in self.servicios):
            raise DatosInvalidosError("Ya existe un servicio con ese identificador.")
        self.servicios.append(servicio)
        logger.info("Servicio agregado: %s", servicio.nombre)

    def crear_reserva(self, identificador, cliente, servicio, duracion, **parametros):
        reserva = Reserva(identificador, cliente, servicio, duracion, **parametros)
        self.reservas.append(reserva)
        return reserva


def ejecutar_pruebas():
    sistema = SistemaSoftwareFJ()
    print("=" * 65)
    print("       SOFTWARE FJ - CUSTOMER, SERVICES AND BOOKINGS")
    print("=" * 65)

    # Operación 1: registro válido de cliente.
    try:
        cliente1 = Cliente("C001", "Laura Gómez", "laura@email.com", "3001234567")
        sistema.registrar_cliente(cliente1)
        print("[1] Cliente válido registrado:", cliente1.describir())
    except SoftwareFJError as error:
        print("[1] Error controlado:", error)
        logger.exception("Operación 1 fallida.")

    # Operación 2: registro inválido de cliente.
    try:
        Cliente("C002", "A", "correo-no-valido", "123")
    except (SoftwareFJError, ValueError) as error:
        print("[2] Registro inválido detectado:", error)
        logger.exception("Operación 2: datos de cliente inválidos.")

    # Operación 3: creación de sala.
    try:
        sala = ReservaSala("S001", "Sala de reuniones", 50000, 12)
        sistema.agregar_servicio(sala)
        print("[3] Servicio creado:", sala.describir())
    except SoftwareFJError as error:
        print("[3] Error:", error)
        logger.exception("Operación 3 fallida.")

    # Operación 4: creación de alquiler de equipos.
    try:
        equipos = AlquilerEquipo("E001", "Proyector", 30000, 5)
        sistema.agregar_servicio(equipos)
        print("[4] Servicio creado:", equipos.describir())
    except SoftwareFJError as error:
        print("[4] Error:", error)
        logger.exception("Operación 4 fallida.")

    # Operación 5: creación de asesoría.
    try:
        asesoria = AsesoriaEspecializada("A001", "Asesoría tecnológica", 80000, "Software")
        sistema.agregar_servicio(asesoria)
        print("[5] Servicio creado:", asesoria.describir())
    except SoftwareFJError as error:
        print("[5] Error:", error)
        logger.exception("Operación 5 fallida.")

    # Operación 6: intento de crear servicio inválido.
    try:
        ReservaSala("S002", "Sala inválida", -100, 0)
    except (SoftwareFJError, ValueError) as error:
        print("[6] Servicio inválido detectado:", error)
        logger.exception("Operación 6: creación de servicio inválido.")

    # Operación 7: reserva exitosa de sala.
    try:
        reserva1 = sistema.crear_reserva("R001", cliente1, sala, 2, personas=8)
        reserva1.confirmar()
        print("[7] Reserva creada y confirmada:", reserva1.describir())
        print("    Costo con impuesto:", reserva1.procesar())
    except SoftwareFJError as error:
        print("[7] Error de reserva:", error)
        logger.exception("Operación 7 fallida.")

    # Operación 8: reserva fallida por superar capacidad.
    try:
        sistema.crear_reserva("R002", cliente1, sala, 2, personas=20)
    except Exception as error:
        print("[8] Reserva incorrecta detectada:", error)
        logger.exception("Operación 8: reserva excede capacidad.")

    # Operación 9: reserva de equipos con descuento.
    try:
        reserva2 = sistema.crear_reserva("R003", cliente1, equipos, 3, cantidad=2)
        reserva2.confirmar()
        costo = reserva2.procesar(impuesto=0.19, descuento=0.10)
        print("[9] Reserva de equipos confirmada. Costo con impuesto y descuento:", round(costo, 2))
    except SoftwareFJError as error:
        print("[9] Error:", error)
        logger.exception("Operación 9 fallida.")

    # Operación 10: asesoría y cancelación de reserva.
    try:
        reserva3 = sistema.crear_reserva("R004", cliente1, asesoria, 1, tema="Seguridad informática")
        reserva3.cancelar()
        print("[10] Reserva de asesoría cancelada:", reserva3.describir())
    except SoftwareFJError as error:
        print("[10] Error:", error)
        logger.exception("Operación 10 fallida.")

    # Demostración de try/except/else/finally y encadenamiento.
    try:
        try:
            int("dato-no-numerico")
        except ValueError as error:
            raise DatosInvalidosError("No se pudo convertir el dato de prueba.") from error
    except DatosInvalidosError as error:
        print("[EXTRA] Excepción encadenada controlada:", error)
        logger.exception("Demostración de encadenamiento de excepciones.")
    else:
        print("[EXTRA] Operación adicional completada.")
    finally:
        print("[FINAL] La ejecución del sistema continúa y termina de forma controlada.")
        logger.info("Finalizó la batería de pruebas.")

    print("\nResumen:")
    print(f"Clientes registrados: {len(sistema.clientes)}")
    print(f"Servicios registrados: {len(sistema.servicios)}")
    print(f"Reservas creadas: {len(sistema.reservas)}")
    print("Revise la carpeta logs para consultar los eventos y errores.")


if __name__ == "__main__":
    ejecutar_pruebas()
