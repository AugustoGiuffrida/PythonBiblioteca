import uuid
from datetime import datetime
from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from python_biblioteca.entidades.usuarios.socio import Socio
    from python_biblioteca.entidades.recursos.recurso import Recurso

class Prestamo:
    """
    Entidad que representa un préstamo activo.
    Vincula un Socio con un Recurso.
    """
    def __init__(self, socio: 'Socio', recurso: 'Recurso', fecha_prestamo: datetime, fecha_vencimiento: datetime):
        """
        Inicializa un Préstamo.

        Args:
            socio (Socio): El socio que realiza el préstamo.
            recurso (Recurso): El recurso prestado.
            fecha_prestamo (datetime): Fecha y hora en que se realiza.
            fecha_vencimiento (datetime): Fecha y hora límite para devolver.
        """
        self._id = uuid.uuid4()
        self._socio = socio
        self._recurso = recurso
        self._fecha_prestamo = fecha_prestamo
        self._fecha_vencimiento = fecha_vencimiento

    @property
    def id(self) -> uuid.UUID:
        """Obtiene el ID único del préstamo."""
        return self._id

    @property
    def socio(self) -> 'Socio':
        """Obtiene el Socio del préstamo."""
        return self._socio

    @property
    def recurso(self) -> 'Recurso':
        """Obtiene el Recurso del préstamo."""
        return self._recurso

    @property
    def fecha_prestamo(self) -> datetime:
        """Obtiene la fecha en que se realizó el préstamo."""
        return self._fecha_prestamo

    @property
    def fecha_vencimiento(self) -> datetime:
        """Obtiene la fecha de vencimiento."""
        return self._fecha_vencimiento
    
    @fecha_vencimiento.setter
    def fecha_vencimiento(self, value: datetime) -> None:
        """Establece la fecha de vencimiento (para demos)."""
        self._fecha_vencimiento = value

    def __str__(self) -> str:
        return (f"Prestamo[{self._id}] (Socio: {self._socio.dni} "
                f"-> Recurso: {self._recurso.id} | "
                f"Vence: {self._fecha_vencimiento.date()})")