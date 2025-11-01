import uuid
from abc import ABC
from python_biblioteca.constantes import EstadoRecurso

class Recurso(ABC):
    """
    Clase base abstracta para todos los recursos de la biblioteca
    (Libros, Revistas, etc.)
    """
    def __init__(self, titulo: str):
        if not titulo:
            raise ValueError("El título no puede estar vacío")
        
        self._id = uuid.uuid4()
        self._titulo = titulo
        self._estado = EstadoRecurso.DISPONIBLE

    @property
    def id(self) -> uuid.UUID:
        """Obtiene el ID único del recurso."""
        return self._id

    @property
    def titulo(self) -> str:
        """Obtiene el título del recurso."""
        return self._titulo

    @property
    def estado(self) -> EstadoRecurso:
        """Obtiene el estado actual (ej. DISPONIBLE, PRESTADO)."""
        return self._estado

    @estado.setter
    def estado(self, nuevo_estado: EstadoRecurso) -> None:
        """Establece el estado del recurso."""
        if not isinstance(nuevo_estado, EstadoRecurso):
            raise TypeError("El estado debe ser una instancia de EstadoRecurso Enum")
        self._estado = nuevo_estado

    def __str__(self) -> str:
        return f"{type(self).__name__} (ID: {self._id}) - '{self._titulo}'"