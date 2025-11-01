from abc import ABC, abstractmethod
from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from python_biblioteca.entidades.recursos.recurso import Recurso

class RecursoService(ABC):
    """
    Interfaz (Strategy) que define la operación para mostrar
    los detalles de un tipo específico de Recurso.
    (Usado por el Registry - HU-003)
    """

    @abstractmethod
    def mostrar_detalle(self, recurso: 'Recurso') -> None:
        """
        Muestra en consola los detalles específicos de un recurso.

        Args:
            recurso (Recurso): El recurso a detallar.
        """
        pass