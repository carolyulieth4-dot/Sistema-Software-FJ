from servicio import Servicio
from excepciones import DatosInvalidosError

class AsesoriaEspecializada(Servicio):
    def __init__(self, identificador, nombre, tarifa_base, especialidad, disponible=True):
        super().__init__(identificador, nombre, tarifa_base, disponible)
        if not isinstance(especialidad, str) or not especialidad.strip():
            raise DatosInvalidosError("La especialidad es obligatoria.")
        self.especialidad = especialidad.strip()

    def validar_parametros(self, **kwargs):
        tema = kwargs.get("tema")
        if not isinstance(tema, str) or len(tema.strip()) < 3:
            raise DatosInvalidosError("Debe indicar un tema de asesoría válido.")
        return True

    def describir(self):
        return f"Asesoría: {self.nombre} | especialidad: {self.especialidad}"
