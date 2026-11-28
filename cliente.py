from entidad import Entidad
from excepciones import DatosInvalidosError

class Cliente(Entidad):
    """Representa un cliente y protege sus datos mediante propiedades."""

    def __init__(self, identificador, nombre, correo, telefono):
        super().__init__(identificador)
        self.nombre = nombre
        self.correo = correo
        self.telefono = telefono

    @property
    def nombre(self):
        return self._nombre

    @nombre.setter
    def nombre(self, valor):
        if not isinstance(valor, str) or len(valor.strip()) < 2:
            raise DatosInvalidosError("El nombre debe tener al menos dos caracteres.")
        self._nombre = valor.strip()

    @property
    def correo(self):
        return self._correo

    @correo.setter
    def correo(self, valor):
        if not isinstance(valor, str) or "@" not in valor or "." not in valor.split("@")[-1]:
            raise DatosInvalidosError("El correo electrónico no tiene un formato válido.")
        self._correo = valor.strip().lower()

    @property
    def telefono(self):
        return self._telefono

    @telefono.setter
    def telefono(self, valor):
        numero = str(valor).strip()
        if not numero.isdigit() or len(numero) < 7:
            raise DatosInvalidosError("El teléfono debe contener al menos 7 dígitos.")
        self._telefono = numero

    def describir(self):
        return f"Cliente {self.nombre} | correo: {self.correo} | teléfono: {self.telefono}"

    def __str__(self):
        return f"{self.identificador} - {self.nombre}"
