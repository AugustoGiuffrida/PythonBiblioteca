from enum import Enum, auto

class TipoEventoPrestamo(Enum):
    """
    Tipos de eventos de negocio que pueden ser observados.
    (HU-007, HU-008)
    """
    PRESTAMO = auto()
    DEVOLUCION = auto()
    VENCIMIENTO = auto()
    RECURSO_AGREGADO = auto()
    SOCIO_REGISTRADO = auto()