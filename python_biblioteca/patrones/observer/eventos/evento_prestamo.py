from typing import Optional, TYPE_CHECKING
from python_biblioteca.patrones.observer.eventos.tipo_evento_prestamo import TipoEventoPrestamo

if TYPE_CHECKING:
    from python_biblioteca.entidades.negocio.prestamo import Prestamo

class EventoPrestamo:
    """
    Representa un evento de negocio ocurrido en la biblioteca.
    Este es el objeto "payload" que se pasa a los Observers.
    """
    
    def __init__(self, tipo_evento: TipoEventoPrestamo, prestamo: Optional['Prestamo'] = None, mensaje: str = ""):
        """
        Inicializa el evento.

        Args:
            tipo_evento (TipoEventoPrestamo): El tipo de evento (ej. PRESTAMO).
            prestamo (Optional[Prestamo]): El préstamo asociado, si aplica.
            mensaje (str): Un mensaje descriptivo opcional.
        """
        self._tipo_evento = tipo_evento
        self._prestamo = prestamo
        self._mensaje = mensaje
    
    @property
    def tipo_evento(self) -> TipoEventoPrestamo:
        return self._tipo_evento

    @property
    def prestamo(self) -> Optional['Prestamo']:
        return self._prestamo

    @property
    def mensaje(self) -> str:
        return self._mensaje