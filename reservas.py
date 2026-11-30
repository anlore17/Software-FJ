
from excepciones import ErrorValidacion, ErrorReserva
from logs import registrar_evento, registrar_error


class Reserva:

    contador = 0

    def __init__(self, cliente, servicio, duracion, **parametros):

        if cliente is None:
            raise ErrorValidacion("Debe seleccionar un cliente.")

        if servicio is None:
            raise ErrorValidacion("Debe seleccionar un servicio.")

        if not isinstance(duracion, (int, float)) or isinstance(duracion, bool) or duracion <= 0:
            raise ErrorValidacion("La duracion debe ser mayor que cero.")

        servicio.validar_parametros(**parametros)

        Reserva.contador += 1

        self.__codigo = Reserva.contador
        self.__cliente = cliente
        self.__servicio = servicio
        self.__duracion = duracion
        self.__parametros = parametros
        self.__estado = "Pendiente"
        self.__costo = 0

        registrar_evento(
            f"Reserva {self.__codigo} creada para {cliente.nombre}"
        )

    @property
    def codigo(self):
        return self.__codigo

    @property
    def estado(self):
        return self.__estado

    @property
    def costo(self):
        return self.__costo

    def procesar(self, impuesto=0, descuento=0):

        if self.__estado != "Pendiente":
            raise ErrorReserva(
                "La reserva no se encuentra pendiente."
            )

        self.__costo = self.__servicio.calcular_costo(
            self.__duracion,
            impuesto,
            descuento,
            **self.__parametros
        )

        registrar_evento(
            f"Costo calculado para reserva {self.__codigo}: {self.__costo}"
        )

        return self.__costo

    def confirmar(self):

        if self.__estado != "Pendiente":
            raise ErrorReserva(
                "Solo se pueden confirmar reservas pendientes."
            )

        if self.__costo <= 0:
            raise ErrorReserva(
                "Primero debe procesar el costo de la reserva."
            )

        self.__estado = "Confirmada"

        registrar_evento(
            f"Reserva {self.__codigo} confirmada."
        )

    def cancelar(self):

        if self.__estado == "Cancelada":
            raise ErrorReserva(
                "La reserva ya se encuentra cancelada."
            )

        if self.__estado == "Confirmada":
            raise ErrorReserva(
                "No se puede cancelar una reserva confirmada."
            )

        self.__estado = "Cancelada"

        registrar_evento(
            f"Reserva {self.__codigo} cancelada."
        )

    def mostrar_reserva(self):

        return (
            f"\nCodigo: {self.__codigo}\n"
            f"Cliente: {self.__cliente.nombre}\n"
            f"Servicio: {self.__servicio.nombre}\n"
            f"Duracion: {self.__duracion} horas\n"
            f"Costo: ${self.__costo:,.2f}\n"
            f"Estado: {self.__estado}"
        )
