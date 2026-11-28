from servicio import Servicio
from excepciones import DatosInvalidosError

class AlquilerEquipo(Servicio):
    def __init__(self, identificador, nombre, tarifa_base, unidades_disponibles, disponible=True):
        super().__init__(identificador, nombre, tarifa_base, disponible)
        if isinstance(unidades_disponibles, bool) or not isinstance(unidades_disponibles, int) or unidades_disponibles < 0:
            raise DatosInvalidosError("Las unidades disponibles deben ser un entero no negativo.")
        self.unidades_disponibles = unidades_disponibles

    def validar_parametros(self, **kwargs):
        cantidad = kwargs.get("cantidad")
        if isinstance(cantidad, bool) or not isinstance(cantidad, int) or cantidad <= 0:
            raise DatosInvalidosError("La cantidad de equipos debe ser un entero positivo.")
        if cantidad > self.unidades_disponibles:
            raise DatosInvalidosError("No hay suficientes equipos disponibles.")
        return True

    def calcular_costo(self, duracion, impuesto=0.0, descuento=0.0, cantidad=1):
        if isinstance(cantidad, bool) or not isinstance(cantidad, int) or cantidad <= 0:
            raise DatosInvalidosError("La cantidad debe ser un entero positivo.")
        return super().calcular_costo(duracion, impuesto, descuento) * cantidad

    def describir(self):
        return f"Alquiler de equipo: {self.nombre} | unidades disponibles: {self.unidades_disponibles}"
