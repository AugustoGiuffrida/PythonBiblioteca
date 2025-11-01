from abc import ABC, abstractmethod
from datetime import datetime
from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from python_biblioteca.entidades.negocio.prestamo import Prestamo

class CalculoMultaStrategy(ABC):
    """
    Interfaz (Strategy) que define la operación para calcular
    la multa de un préstamo devuelto con retraso.
    (HU-009, HU-010)
    """

    @abstractmethod
    def calcular_multa(
        self,
        prestamo: 'Prestamo',
        fecha_devolucion: datetime
    ) -> float:
        """
        Calcula la multa basada en el préstamo y la fecha de devolución.

        Args:
            prestamo (Prestamo): El préstamo que se está cerrando.
            fecha_devolucion (datetime): La fecha real de devolución.

        Returns:
            float: El monto de la multa (0.0 si no hay multa).
        """
        pass