"""
Constantes centralizadas del Sistema de Gestión de Biblioteca.
"""
from enum import Enum, auto

# ============================================================================
# CONSTANTES DE PRÉSTAMOS
# ============================================================================
DIAS_PRESTAMO_LIBRO = 15
DIAS_PRESTAMO_REVISTA = 7

# ============================================================================
# CONSTANTES DE MULTAS (STRATEGY)
# ============================================================================
TARIFA_MULTA_POR_DIA = 50.0  # $50 por día de retraso
TARIFA_MULTA_FIJA = 300.0   # $300 tarifa única por retraso

# ============================================================================
# CONSTANTES DE TAREAS PROGRAMADAS (OBSERVER)
# ============================================================================
INTERVALO_CONTROL_VENCIMIENTOS = 3.0  # Segundos (para demo)
THREAD_JOIN_TIMEOUT = 2.0             # Segundos

# ============================================================================
# CONSTANTES DE PERSISTENCIA
# ============================================================================
DIRECTORIO_DATA = "data"
ARCHIVO_PERSISTENCIA = "biblioteca.dat"

# ============================================================================
# ENUMERACIONES (ESTADOS)
# ============================================================================

class EstadoRecurso(Enum):
    """Define los estados posibles de un Recurso."""
    DISPONIBLE = auto()
    PRESTADO = auto()
    RESERVADO = auto()
    EN_REPARACION = auto()