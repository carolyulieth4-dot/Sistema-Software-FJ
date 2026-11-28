class SoftwareFJError(Exception):
    """Excepción base del sistema Software FJ."""

class DatosInvalidosError(SoftwareFJError):
    """Se presenta cuando los datos ingresados no son válidos."""

class ServicioNoDisponibleError(SoftwareFJError):
    """Se presenta cuando un servicio no está disponible."""

class ReservaInvalidaError(SoftwareFJError):
    """Se presenta cuando una reserva no puede procesarse."""

class OperacionNoPermitidaError(SoftwareFJError):
    """Se presenta cuando se intenta una operación no permitida."""
