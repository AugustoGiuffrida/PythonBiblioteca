from datetime import datetime
from typing import TYPE_CHECKING
from python_biblioteca.patrones.strategy.calculo_multa_strategy import CalculoMultaStrategy

if TYPE_CHECKING:
    from python_biblioteca.entidades.negocio.prestamo import Prestamo

class CalculoMultaTarifaFija(CalculoMultaStrategy):
    """
    Estrategia Concreta: Aplica una tarifa fija única si
    hay cualquier cantidad de retraso. (HU-010)
    """

    def __init__(self, tarifa_fija: float):
        if tarifa_fija < 0:
            raise ValueError("La tarifa fija no puede ser negativa.")
        self._tarifa_fija = tarifa_fija

    def calcular_multa(
        self,
        prestamo: 'Prestamo',
        fecha_devolucion: datetime
    ) -> float:
        """
        Retorna 0.0 o la tarifa fija.
        """
        # Comparamos solo las fechas, ignorando la hora
        if fecha_devolucion.date() > prestamo.fecha_vencimiento.date():
            return self._tarifa_fija  # Aplica la tarifa fija completa
        
        return 0.0  # No hay multa