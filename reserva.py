
import math

from entidad import Entidad
from excepciones import ReservaInvalidaError, OperacionNoPermitidaError
from gestor_logs import logger


class Reserva(Entidad):
    """Integra cliente, servicio, duración y estado de una reserva."""

    ESTADOS = ("PENDIENTE", "CONFIRMADA", "CANCELADA")

    def __init__(self, identificador, cliente, servicio, duracion, **parametros):
        super().__init__(identificador)

        if cliente is None or servicio is None:
            raise ReservaInvalidaError(
                "La reserva requiere un cliente y un servicio."
            )

        if (
            isinstance(duracion, bool)
            or not isinstance(duracion, (int, float))
            or not math.isfinite(duracion)
            or duracion <= 0
        ):
            raise ReservaInvalidaError(
                "La duración debe ser un número positivo y válido."
            )

        servicio.validar_disponibilidad()
        servicio.validar_parametros(**parametros)

        self.cliente = cliente
        self.servicio = servicio
        self.duracion = duracion
        self.parametros = parametros
        self.estado = "PENDIENTE"

        logger.info(
            "Reserva %s creada para %s.",
            self.identificador,
            cliente.nombre
        )

    def confirmar(self):
        if self.estado != "PENDIENTE":
            raise OperacionNoPermitidaError(
                "Solo se pueden confirmar reservas pendientes."
            )

        self.estado = "CONFIRMADA"
        logger.info("Reserva %s confirmada.", self.identificador)

    def cancelar(self):
        if self.estado == "CANCELADA":
            raise OperacionNoPermitidaError(
                "La reserva ya está cancelada."
            )

        self.estado = "CANCELADA"
        logger.info("Reserva %s cancelada.", self.identificador)

    def procesar(self, impuesto=0.19, descuento=0.0):
        if self.estado != "CONFIRMADA":
            raise OperacionNoPermitidaError(
                "Solo se pueden procesar reservas confirmadas."
            )

        try:
            self.servicio.validar_disponibilidad()

            parametros_costo = {}

            if "cantidad" in self.parametros:
                parametros_costo["cantidad"] = self.parametros["cantidad"]

            costo = self.servicio.calcular_costo(
                self.duracion,
                impuesto,
                descuento,
                **parametros_costo
            )

        except Exception as error:
            logger.exception(
                "Error al procesar la reserva %s.",
                self.identificador
            )

            raise ReservaInvalidaError(
                f"No fue posible procesar la reserva {self.identificador}."
            ) from error

        else:
            logger.info(
                "Reserva %s procesada. Costo: %.2f",
                self.identificador,
                costo
            )
            return costo

        finally:
            logger.info(
                "Finalizó el intento de procesamiento de reserva %s.",
                self.identificador
            )

    def describir(self):
        return (
            f"Reserva {self.identificador} | "
            f"cliente: {self.cliente.nombre} | "
            f"servicio: {self.servicio.nombre} | "
            f"duración: {self.duracion} | "
            f"estado: {self.estado}"
        )
