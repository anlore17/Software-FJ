from reservas import Reserva
from excepciones import ErrorValidacion, ErrorReserva
from logs import registrar_evento, registrar_error


class SistemaSoftwareFJ:

    def __init__(self):

        self.clientes = []
        self.servicios = []
        self.reservas = []

        registrar_evento("Sistema Software FJ iniciado.")

    # Registrar cliente
    def registrar_cliente(self, cliente):

        for c in self.clientes:
            if c.identificacion == cliente.identificacion:
                raise ErrorValidacion("El cliente ya esta registrado.")

        self.clientes.append(cliente)

        registrar_evento(
            f"Cliente registrado: {cliente.nombre}"
        )

    # Consultar clientes
    def consultar_clientes(self):

        if not self.clientes:
            print("No hay clientes registrados.")
            return

        for cliente in self.clientes:
            print(cliente.mostrar_informacion())
            print("--------------------------")

    # Registrar servicio
    def registrar_servicio(self, servicio):

        for s in self.servicios:
            if s.nombre == servicio.nombre:
                raise ErrorValidacion("El servicio ya esta registrado.")

        self.servicios.append(servicio)

        registrar_evento(
            f"Servicio registrado: {servicio.nombre}"
        )

    # Consultar servicios
    def consultar_servicios(self):

        if not self.servicios:
            print("No hay servicios registrados.")
            return

        for servicio in self.servicios:
            print(servicio.describir_servicio())
            print("--------------------------")

    # Buscar cliente
    def buscar_cliente(self, identificacion):

        for cliente in self.clientes:
            if cliente.identificacion == identificacion:
                return cliente

        raise ErrorValidacion("Cliente no encontrado.")

    # Buscar servicio
    def buscar_servicio(self, nombre):

        for servicio in self.servicios:
            if servicio.nombre.lower() == nombre.lower():
                return servicio

        raise ErrorValidacion("Servicio no encontrado.")

    # Crear reserva
    def crear_reserva(self, identificacion, nombre_servicio,
                      duracion, **parametros):

        cliente = self.buscar_cliente(identificacion)

        servicio = self.buscar_servicio(nombre_servicio)

        reserva = Reserva(
            cliente,
            servicio,
            duracion,
            **parametros
        )

        self.reservas.append(reserva)

        registrar_evento(
            f"Reserva {reserva.codigo} creada correctamente."
        )

        return reserva

    # Consultar reservas
    def consultar_reservas(self):

        if not self.reservas:
            print("No hay reservas registradas.")
            return

        for reserva in self.reservas:
            print(reserva.mostrar_reserva())
            print("--------------------------")

    # Confirmar reserva
    def confirmar_reserva(self, codigo):

        for reserva in self.reservas:

            if reserva.codigo == codigo:
                reserva.procesar()
                reserva.confirmar()

                print("Reserva confirmada correctamente.")
                return

        raise ErrorReserva("No se encontro la reserva.")

    # Cancelar reserva
    def cancelar_reserva(self, codigo):

        for reserva in self.reservas:

            if reserva.codigo == codigo:
                reserva.cancelar()

                print("Reserva cancelada correctamente.")
                return

        raise ErrorReserva("No se encontro la reserva.")
