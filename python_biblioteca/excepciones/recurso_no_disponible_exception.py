from python_biblioteca.excepciones.biblioteca_exception import BibliotecaException
from python_biblioteca.excepciones.mensajes_exception import (
    MSG_USER_RECURSO_NO_DISPONIBLE,
    MSG_TECH_RECURSO_NO_DISPONIBLE
)
from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from python_biblioteca.entidades.recursos.recurso import Recurso

class RecursoNoDisponibleException(BibliotecaException):
    """
    Lanzada cuando se intenta prestar un recurso que
    no está en estado DISPONIBLE. (HU-005)
    """
    
    def __init__(self, recurso: 'Recurso'):
        super().__init__(MSG_USER_RECURSO_NO_DISPONIBLE, MSG_TECH_RECURSO_NO_DISPONIBLE)
        self._recurso = recurso

    @property
    def recurso(self) -> 'Recurso':
        return self._recurso