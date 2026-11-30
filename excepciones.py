
# Excepciones personalizadas del sistema Software FJ

class ErrorSistema(Exception):
    """Error general del sistema."""
    pass


class ErrorValidacion(ErrorSistema):
    """Error cuando los datos ingresados no son validos."""
    pass


class ErrorReserva(ErrorSistema):
    """Error relacionado con las reservas."""
    pass


class ServicioNoDisponible(ErrorSistema):
    """Error cuando un servicio no esta disponible."""
    pass


class ClienteNoEncontrado(ErrorSistema):
    """Error cuando el cliente no existe."""
    pass
