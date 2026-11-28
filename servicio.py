from abc import abstractmethod
from entidad import Entidad
from excepciones import DatosInvalidosError

class Servicio(Entidad):
    """Clase abstracta para los servicios ofrecidos por Software FJ."""

    def __init__(self, identificador, nombre, tarifa_base, disponible=True):
        super().__init__(identificador)
        if not isinstance(tarifa_base, (int, float)) or tarifa_base <= 0:
            raise DatosInvalidosError("La tarifa base debe ser un número positivo.")
        self.nombre = nombre
        self.tarifa_base = float(tarifa_base)
        self.disponible = bool(disponible)

    def validar_disponibilidad(self):
        if not self.disponible:
            from excepciones import ServicioNoDisponibleError
            raise ServicioNoDisponibleError(f"El servicio '{self.nombre}' no está disponible.")

    def calcular_costo(self, duracion, impuesto=0.0, descuento=0.0):
        """
        Simula sobrecarga mediante parámetros opcionales:
        calcular_costo(duracion), calcular_costo(duracion, impuesto),
        calcular_costo(duracion, impuesto, descuento).
        """
        if not isinstance(duracion, (int, float)) or duracion <= 0:
            raise DatosInvalidosError("La duración debe ser mayor que cero.")
        if not 0 <= impuesto <= 1 or not 0 <= descuento <= 1:
            raise DatosInvalidosError("Impuesto y descuento deben estar entre 0 y 1.")
        subtotal = self.tarifa_base * duracion
        return round(subtotal * (1 + impuesto) * (1 - descuento), 2)

    @abstractmethod
    def describir(self):
        raise NotImplementedError

    @abstractmethod
    def validar_parametros(self, **kwargs):
        raise NotImplementedError
