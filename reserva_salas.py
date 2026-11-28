from servicio import Servicio
from excepciones import DatosInvalidosError

class ReservaSala(Servicio):
    def __init__(self, identificador, nombre, tarifa_base, capacidad, disponible=True):
        super().__init__(identificador, nombre, tarifa_base, disponible)
        self.capacidad = capacidad
        if isinstance(capacidad, bool) or not isinstance(capacidad, int) or capacidad <= 0:
            raise DatosInvalidosError("La capacidad de la sala debe ser un entero positivo.")

    def validar_parametros(self, **kwargs):
        personas = kwargs.get("personas")
        if isinstance(personas, bool) or not isinstance(personas, int) or personas <= 0:
            raise DatosInvalidosError("Debe indicar una cantidad válida de personas.")
        if personas > self.capacidad:
            raise DatosInvalidosError("La cantidad de personas supera la capacidad de la sala.")
        return True

    def describir(self):
        return f"Sala: {self.nombre} | capacidad: {self.capacidad} personas"
