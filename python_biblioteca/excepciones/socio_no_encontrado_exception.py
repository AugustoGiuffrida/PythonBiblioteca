from python_biblioteca.excepciones.biblioteca_exception import BibliotecaException
from python_biblioteca.excepciones.mensajes_exception import (
    MSG_USER_SOCIO_NO_ENCONTRADO,
    MSG_TECH_SOCIO_NO_ENCONTRADO
)

class SocioNoEncontradoException(BibliotecaException):
    """
    Lanzada cuando un DNI de socio no se encuentra. (FE-002)
    """
    
    def __init__(self, dni: int):
        super().__init__(MSG_USER_SOCIO_NO_ENCONTRADO, MSG_TECH_SOCIO_NO_ENCONTRADO)
        self._dni = dni

    @property
    def dni(self) -> int:
        return self._dni