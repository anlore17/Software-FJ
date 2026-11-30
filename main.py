from sistema import SistemaSoftwareFJ
from entidades import Cliente
from servicios import (
    ReservaSala,
    AlquilerEquipo,
    AsesoriaEspecializada
)
from excepciones import ErrorSistema
from logs import registrar_evento, registrar_error


sistema = SistemaSoftwareFJ()


def mostrar_menu():

    print("\n====================================")
    print("          SOFTWARE FJ")
    print(" SISTEMA DE CLIENTES Y RESERVAS")
    print("====================================")
    print("1. Registrar cliente")
    print("2. Consultar clientes")
    print("3. Registrar servicio")
    print("4. Consultar servicios")
    print("5. Crear reserva")
    print("6. Confirmar reserva")
    print("7. Cancelar reserva")
    print("8. Consultar reservas")
    print("9. Salir")
    print("====================================")


def ejecutar_programa():

    while True:

        mostrar_menu()

        try:
            opcion = int(input("Seleccione una opcion: "))

        except ValueError as error:
            print("Error: debe ingresar un numero.")
            registrar_error(f"Error en el menu: {error}")
            continue

        try:

            if opcion == 1:

                identificacion = input("Identificacion: ")
                nombre = input("Nombre: ")
                correo = input("Correo: ")
                telefono = input("Telefono: ")

                cliente = Cliente(
                    identificacion,
                    nombre,
                    correo,
                    telefono
                )

                sistema.registrar_cliente(cliente)

                print("Cliente registrado correctamente.")

            elif opcion == 2:

                print("ENTRASTE A CONSULTAR CLIENTES")
                sistema.consultar_clientes()
                input("Presiona Enter para continuar...")

            elif opcion == 3:

                print("\nTIPOS DE SERVICIO")
                print("1. Reserva de sala")
                print("2. Alquiler de equipo")
                print("3. Asesoria especializada")

                tipo = int(input("Seleccione el servicio: "))

                nombre = input("Nombre del servicio: ")
                tarifa = float(input("Tarifa por hora: "))

                if tipo == 1:

                    capacidad = int(input("Capacidad de la sala: "))

                    servicio = ReservaSala(
                        nombre, tarifa, capacidad
                    )

                elif tipo == 2:

                    cantidad = int(input("Cantidad disponible: "))

                    servicio = AlquilerEquipo(
                        nombre, tarifa, cantidad
                    )

                elif tipo == 3:

                    especialidad = input("Especialidad: ")

                    servicio = AsesoriaEspecializada(
                        nombre, tarifa, especialidad
                    )

                else:
                    raise ErrorSistema("Tipo de servicio incorrecto.")

                sistema.registrar_servicio(servicio)

                print("Servicio registrado correctamente.")

            elif opcion == 4:

                 print("ENTRASTE A CONSULTAR SERVICIOS")
                 sistema.consultar_servicios()
                 input("Presiona Enter para continuar...")

            elif opcion == 5:

                identificacion = input("Identificacion del cliente: ")
                nombre_servicio = input("Nombre del servicio: ")
                duracion = float(input("Duracion en horas: "))

                parametros = {}

                servicio = sistema.buscar_servicio(nombre_servicio)

                if isinstance(servicio, ReservaSala):

                    parametros["asistentes"] = int(
                        input("Cantidad de asistentes: ")
                    )

                elif isinstance(servicio, AlquilerEquipo):

                    parametros["cantidad"] = int(
                        input("Cantidad de equipos: ")
                    )

                elif isinstance(servicio, AsesoriaEspecializada):

                    parametros["modalidad"] = input(
                        "Modalidad (virtual/presencial): "
                    ).lower()

                reserva = sistema.crear_reserva(
                    identificacion,
                    nombre_servicio,
                    duracion,
                    **parametros
                )

                costo = reserva.procesar()

                print("Reserva creada correctamente.")
                print(f"Costo total: ${costo:,.2f}")

            elif opcion == 6:

                codigo = int(input("Codigo de la reserva: "))

                sistema.confirmar_reserva(codigo)

            elif opcion == 7:

                codigo = int(input("Codigo de la reserva: "))

                sistema.cancelar_reserva(codigo)

            elif opcion == 8:

                sistema.consultar_reservas()

            elif opcion == 9:

                registrar_evento("Sistema cerrado.")
                print("Gracias por utilizar Software FJ.")
                break

            else:

                print("Opcion no valida.")

        except ErrorSistema as error:

            print(f"Error controlado: {error}")
            registrar_error(str(error))

        except (ValueError, TypeError) as error:

            print(f"Error en los datos ingresados: {error}")
            registrar_error(str(error))

        except Exception as error:

            print("Se presento un error inesperado.")
            registrar_error(str(error))


if __name__ == "__main__":
    ejecutar_programa()
