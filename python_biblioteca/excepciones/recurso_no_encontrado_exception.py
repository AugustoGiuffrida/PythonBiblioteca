from python_biblioteca.excepciones.biblioteca_exception import BibliotecaException
from python_biblioteca.excepciones.mensajes_exception import (
    MSG_USER_RECURSO_NO_ENCONTRADO,
    MSG_TECH_RECURSO_NO_ENCONTRADO
)

class RecursoNoEncontradoException(BibliotecaException):
    """Lanzada cuando un ID de recurso no se encuentra."""
    
    def __init__(self, recurso_id: str):
        super().__init__(MSG_USER_RECURSO_NO_ENCONTRADO, MSG_TECH_RECURSO_NO_ENCONTRADO)
        self._recurso_id = recurso_id

    @property
    def recurso_id(self) -> str:
        return self._recurso_id