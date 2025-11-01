from abc import ABC
from typing import Generic, TypeVar, List
from python_biblioteca.patrones.observer.observer import Observer

T = TypeVar('T')

class Observable(Generic[T], ABC):
    """
    Clase base abstracta Observable (Sujeto).
    Mantiene una lista de Observers y les notifica de eventos.
    (HU-007, HU-008)
    """

    def __init__(self):
        """Inicializa la lista de observadores."""
        self._observadores: List[Observer[T]] = []

    def add_observer(self, observador: Observer[T]) -> None:
        """Añade un nuevo observador."""
        if observador not in self._observadores:
            self._observadores.append(observador)

    def remove_observer(self, observador: Observer[T]) -> None:
        """Elimina un observador registrado."""
        if observador in self._observadores:
            self._observadores.remove(observador)        

    def notify_observers(self, evento: T) -> None:
        """
        Notifica a todos los observadores suscritos sobre un nuevo evento.
        """
        # Itera sobre una copia para permitir la desuscripción durante la notificación
        for observador in list(self._observadores):
            observador.actualizar(evento)