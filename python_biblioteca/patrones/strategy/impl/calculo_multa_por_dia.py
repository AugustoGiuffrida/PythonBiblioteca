from datetime import datetime
from typing import TYPE_CHECKING
from python_biblioteca.patrones.strategy.calculo_multa_strategy import CalculoMultaStrategy

if TYPE_CHECKING:
    from python_biblioteca.entidades.negocio.prestamo import Prestamo

class CalculoMultaPorDia(CalculoMultaStrategy):
    """
    Estrategia Concreta: Calcula la multa multiplicando
    los días de retraso por una tarifa diaria. (HU-009)
    """

    def __init__(self, tarifa_por_dia: float):
        if tarifa_por_dia < 0:
            raise ValueError("La tarifa por día no puede ser negativa.")
        self._tarifa_por_dia = tarifa_por_dia

    def calcular_multa(
        self,
        prestamo: 'Prestamo',
        fecha_devolucion: datetime
    ) -> float:
        """
        Calcula: (días de retraso) * (tarifa).
        """
        # Comparamos solo las fechas, ignorando la hora
        if fecha_devolucion.date() <= prestamo.fecha_vencimiento.date():
            return 0.0  # No hay multa si se devuelve a tiempo

        dias_retraso = (fecha_devolucion.date() - prestamo.fecha_vencimiento.date()).days
        
        multa = dias_retraso * self._tarifa_por_dia
        return round(multa, 2)