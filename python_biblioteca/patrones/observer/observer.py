from abc import ABC, abstractmethod
from typing import Generic, TypeVar

T = TypeVar('T')

class Observer(Generic[T], ABC):
    """
    Interfaz abstracta Observer. (HU-007)
    """

    @abstractmethod
    def actualizar(self, evento: T) -> None:
        """
        Recibe la notificación de un evento desde el Sujeto (Observable).
        
        Args:
            evento (T): El objeto de evento.
        """
        pass