
from abc import ABC, abstractmethod
from excepciones import ErrorValidacion


# Clase abstracta
class Entidad(ABC):

    def __init__(self, identificacion):
        self.__identificacion = identificacion

    @property
    def identificacion(self):
        return self.__identificacion

    @abstractmethod
    def mostrar_informacion(self):
        pass


# Clase Cliente
class Cliente(Entidad):

    def __init__(self, identificacion, nombre, correo, telefono):

        super().__init__(identificacion)

        if not nombre or not nombre.strip():
            raise ErrorValidacion("El nombre es obligatorio.")

        if "@" not in correo or "." not in correo:
            raise ErrorValidacion("El correo no es valido.")

        if not telefono.isdigit() or len(telefono) < 7:
            raise ErrorValidacion("El telefono no es valido.")

        self.__nombre = nombre
        self.__correo = correo
        self.__telefono = telefono

    @property
    def nombre(self):
        return self.__nombre

    def mostrar_informacion(self):
        return (
            f"Identificacion: {self.identificacion}\n"
            f"Nombre: {self.__nombre}\n"
            f"Correo: {self.__correo}\n"
            f"Telefono: {self.__telefono}"
        )
