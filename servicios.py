
from abc import ABC, abstractmethod
from excepciones import ErrorValidacion, ServicioNoDisponible


# Clase abstracta Servicio
class Servicio(ABC):

    def __init__(self, nombre, tarifa_base, disponible=True):

        if not nombre or not nombre.strip():
            raise ErrorValidacion("El nombre del servicio es obligatorio.")

        if not isinstance(tarifa_base, (int, float)) or isinstance(tarifa_base, bool) or tarifa_base <= 0:
            raise ErrorValidacion("La tarifa debe ser mayor que cero.")

        self.__nombre = nombre
        self.__tarifa_base = tarifa_base
        self.__disponible = disponible

    @property
    def nombre(self):
        return self.__nombre

    @property
    def tarifa_base(self):
        return self.__tarifa_base

    @property
    def disponible(self):
        return self.__disponible

    def verificar_disponibilidad(self):
        if not self.__disponible:
            raise ServicioNoDisponible(
                f"El servicio {self.__nombre} no esta disponible."
            )

    def calcular_total(self, duracion, impuesto=0, descuento=0):

        if not isinstance(duracion, (int, float)) or isinstance(duracion, bool) or duracion <= 0:
            raise ErrorValidacion("La duracion debe ser mayor que cero.")

        if not isinstance(impuesto, (int, float)) or isinstance(impuesto, bool) or not 0 <= impuesto <= 100:
            raise ErrorValidacion("El impuesto debe estar entre 0 y 100.")

        if not isinstance(descuento, (int, float)) or isinstance(descuento, bool) or not 0 <= descuento <= 100:
            raise ErrorValidacion("El descuento debe estar entre 0 y 100.")

        subtotal = self.__tarifa_base * duracion
        valor_descuento = subtotal * descuento / 100
        valor_impuesto = (subtotal - valor_descuento) * impuesto / 100

        return subtotal - valor_descuento + valor_impuesto

    @abstractmethod
    def calcular_costo(self, duracion, impuesto=0, descuento=0, **kwargs):
        pass

    @abstractmethod
    def describir_servicio(self):
        pass

    @abstractmethod
    def validar_parametros(self, **kwargs):
        pass


# Servicio 1: Reserva de salas
class ReservaSala(Servicio):

    def __init__(self, nombre, tarifa_base, capacidad, disponible=True):
        super().__init__(nombre, tarifa_base, disponible)

        if not isinstance(capacidad, int) or isinstance(capacidad, bool) or capacidad <= 0:
            raise ErrorValidacion("La capacidad de la sala debe ser positiva.")

        self.__capacidad = capacidad

    def validar_parametros(self, **kwargs):

        asistentes = kwargs.get("asistentes", 1)

        if not isinstance(asistentes, int) or isinstance(asistentes, bool) or asistentes <= 0:
            raise ErrorValidacion("La cantidad de asistentes no es valida.")

        if asistentes > self.__capacidad:
            raise ErrorValidacion("La sala no tiene capacidad suficiente.")

        self.verificar_disponibilidad()

    def calcular_costo(self, duracion, impuesto=0, descuento=0, **kwargs):

        self.validar_parametros(**kwargs)
        return self.calcular_total(duracion, impuesto, descuento)

    def describir_servicio(self):
        return f"Sala: {self.nombre} | Capacidad: {self.__capacidad} personas"


# Servicio 2: Alquiler de equipos
class AlquilerEquipo(Servicio):

    def __init__(self, nombre, tarifa_base, cantidad_disponible, disponible=True):
        super().__init__(nombre, tarifa_base, disponible)

        if not isinstance(cantidad_disponible, int) or isinstance(cantidad_disponible, bool) or cantidad_disponible < 0:
            raise ErrorValidacion("La cantidad de equipos no es valida.")

        self.__cantidad_disponible = cantidad_disponible

    def validar_parametros(self, **kwargs):

        cantidad = kwargs.get("cantidad", 1)

        if not isinstance(cantidad, int) or isinstance(cantidad, bool) or cantidad <= 0:
            raise ErrorValidacion("La cantidad solicitada debe ser positiva.")

        if cantidad > self.__cantidad_disponible:
            raise ErrorValidacion("No hay suficientes equipos disponibles.")

        self.verificar_disponibilidad()

    def calcular_costo(self, duracion, impuesto=0, descuento=0, **kwargs):

        self.validar_parametros(**kwargs)

        cantidad = kwargs.get("cantidad", 1)

        total = self.calcular_total(duracion, impuesto, descuento)

        return total * cantidad

    def describir_servicio(self):
        return (
            f"Equipo: {self.nombre} | "
            f"Unidades disponibles: {self.__cantidad_disponible}"
        )


# Servicio 3: Asesorias especializadas
class AsesoriaEspecializada(Servicio):

    def __init__(self, nombre, tarifa_base, especialidad, disponible=True):
        super().__init__(nombre, tarifa_base, disponible)

        if not especialidad or not especialidad.strip():
            raise ErrorValidacion("La especialidad es obligatoria.")

        self.__especialidad = especialidad

    def validar_parametros(self, **kwargs):

        modalidad = kwargs.get("modalidad", "virtual")

        if modalidad not in ["virtual", "presencial"]:
            raise ErrorValidacion("La modalidad debe ser virtual o presencial.")

        self.verificar_disponibilidad()

    def calcular_costo(self, duracion, impuesto=0, descuento=0, **kwargs):

        self.validar_parametros(**kwargs)
        return self.calcular_total(duracion, impuesto, descuento)

    def describir_servicio(self):
        return f"Asesoria: {self.nombre} | Especialidad: {self.__especialidad}"
