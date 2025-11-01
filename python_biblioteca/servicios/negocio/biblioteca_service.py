import os
import pickle
from datetime import datetime, timedelta
from typing import List, Optional, Type, Dict, Any
import uuid

# Entidades
from python_biblioteca.entidades.usuarios.socio import Socio
from python_biblioteca.entidades.recursos.recurso import Recurso
from python_biblioteca.entidades.negocio.prestamo import Prestamo
from python_biblioteca.constantes import EstadoRecurso

# Patrones
from python_biblioteca.patrones.observer.observable import Observable
from python_biblioteca.patrones.observer.eventos.evento_prestamo import EventoPrestamo
from python_biblioteca.patrones.observer.eventos.tipo_evento_prestamo import TipoEventoPrestamo
from python_biblioteca.patrones.strategy.calculo_multa_strategy import CalculoMultaStrategy

# Excepciones
from python_biblioteca.excepciones.socio_no_encontrado_exception import SocioNoEncontradoException
from python_biblioteca.excepciones.recurso_no_encontrado_exception import RecursoNoEncontradoException
from python_biblioteca.excepciones.recurso_no_disponible_exception import RecursoNoDisponibleException
from python_biblioteca.excepciones.persistencia_exception import PersistenciaException


class BibliotecaService(Observable[EventoPrestamo]):
    """
    Servicio principal que orquesta la lógica de negocio.
    Maneja las colecciones de socios, recursos y préstamos.
    
    - Es el Contexto para el patrón Strategy (Cálculo de Multas).
    - Es un Sujeto/Observable para eventos de negocio (Préstamos).
    """
    
    def __init__(self):
        super().__init__()
        self._socios: Dict[int, Socio] = {}
        self._recursos: Dict[uuid.UUID, Recurso] = {}
        self._prestamos_activos: Dict[uuid.UUID, Prestamo] = {}
        
        # Patrón Strategy: Mantiene la estrategia de cálculo de multa
        self._calculo_multa_strategy: Optional[CalculoMultaStrategy] = None

    # --- Gestión de Entidades ---
    
    def add_socio(self, socio: Socio) -> None:
        """Añade un socio al sistema."""
        if socio.dni in self._socios:
            raise ValueError(f"Ya existe un socio con el DNI {socio.dni}")
        self._socios[socio.dni] = socio

    def get_socio(self, dni: int) -> Optional[Socio]:
        """Busca un socio por DNI."""
        return self._socios.get(dni)
    
    def get_socios(self) -> List[Socio]:
        """Obtiene una lista de todos los socios."""
        return list(self._socios.values())

    def add_recurso(self, recurso: Recurso) -> None:
        """Añade un recurso al sistema."""
        if recurso.id in self._recursos:
            raise ValueError(f"Ya existe un recurso con el ID {recurso.id}")
        self._recursos[recurso.id] = recurso

    def get_recurso(self, recurso_id: uuid.UUID) -> Optional[Recurso]:
        """Busca un recurso por ID."""
        return self._recursos.get(recurso_id)

    def get_recursos(self) -> List[Recurso]:
        """Obtiene una lista de todos los recursos."""
        return list(self._recursos.values())
        
    def get_prestamos_activos(self) -> List[Prestamo]:
        """Obtiene la lista de préstamos activos."""
        return list(self._prestamos_activos.values())

    # --- Lógica de Negocio (HU-005) ---

    def realizar_prestamo(self, dni_socio: int, recurso_id: uuid.UUID, dias_prestamo: int) -> Prestamo:
        """
        Orquesta la lógica de negocio para realizar un préstamo.
        
        Args:
            dni_socio (int): DNI del socio.
            recurso_id (uuid.UUID): ID del recurso.
            dias_prestamo (int): Duración del préstamo.

        Returns:
            Prestamo: El registro del préstamo creado.
            
        Raises:
            SocioNoEncontradoException: Si el DNI no existe.
            RecursoNoEncontradoException: Si el ID del recurso no existe.
            RecursoNoDisponibleException: Si el recurso no está DISPONIBLE.
        """
        # 1. Validar Socio
        socio = self.get_socio(dni_socio)
        if socio is None:
            raise SocioNoEncontradoException(dni=dni_socio)
            
        # 2. Validar Recurso
        recurso = self.get_recurso(recurso_id)
        if recurso is None:
            raise RecursoNoEncontradoException(recurso_id=recurso_id)
            
        # 3. Validar Disponibilidad (HU-005 Criterio 3)
        if recurso.estado != EstadoRecurso.DISPONIBLE:
            raise RecursoNoDisponibleException(recurso=recurso)
            
        # 4. Crear Préstamo
        fecha_prestamo = datetime.now()
        fecha_vencimiento = fecha_prestamo + timedelta(days=dias_prestamo)
        
        prestamo = Prestamo(socio, recurso, fecha_prestamo, fecha_vencimiento)
        
        # 5. Actualizar Estados
        recurso.estado = EstadoRecurso.PRESTADO
        self._prestamos_activos[prestamo.id] = prestamo
        
        # 6. Notificar (Patrón Observer - HU-007)
        evento = EventoPrestamo(TipoEventoPrestamo.PRESTAMO, prestamo)
        self.notify_observers(evento)
        
        return prestamo

    # --- Lógica de Negocio (HU-006) ---
    
    def _cerrar_prestamo(self, prestamo_id: uuid.UUID) -> Optional[Prestamo]:
        """Helper para finalizar un préstamo."""
        prestamo = self._prestamos_activos.pop(prestamo_id, None)
        
        if prestamo:
            # Actualizar estado del recurso (HU-006 Criterio 2)
            prestamo.recurso.estado = EstadoRecurso.DISPONIBLE
            
            # Notificar (Patrón Observer)
            evento = EventoPrestamo(TipoEventoPrestamo.DEVOLUCION, prestamo)
            self.notify_observers(evento)
            
        return prestamo

    # --- Lógica de Negocio (HU-009, HU-010 - Strategy) ---

    def set_calculo_multa_strategy(self, strategy: CalculoMultaStrategy) -> None:
        """
        Inyecta la estrategia de cálculo de multas.
        (Contexto del Patrón Strategy)
        """
        self._calculo_multa_strategy = strategy

    def procesar_devolucion_y_calcular_multa(
        self, 
        prestamo_id: uuid.UUID, 
        fecha_devolucion: datetime
    ) -> float:
        """
        Procesa una devolución y DELEGA el cálculo de la multa
        a la estrategia inyectada.
        
        Args:
            prestamo_id (uuid.UUID): ID del préstamo a cerrar.
            fecha_devolucion (datetime): Fecha/hora de la devolución.

        Returns:
            float: El monto de la multa calculada (0.0 si no hay).
        """
        # 1. Recuperar el préstamo (sin cerrarlo aún)
        prestamo = self._prestamos_activos.get(prestamo_id)
        if prestamo is None:
            # Podría ser un préstamo ya devuelto, no es un error crítico
            return 0.0 
            
        # 2. Calcular Multa (Patrón Strategy)
        multa = 0.0
        if self._calculo_multa_strategy:
            multa = self._calculo_multa_strategy.calcular_multa(prestamo, fecha_devolucion)
        
        if multa > 0:
            prestamo.socio.agregar_multa(multa)
            
        # 3. Cerrar el Préstamo (HU-006)
        self._cerrar_prestamo(prestamo_id)
        
        return multa

    # --- Persistencia (HU-011, HU-012) ---

    def persistir_estado(self, directorio: str, archivo: str) -> None:
        """
        Guarda (serializa) el estado completo del servicio en disco.
        """
        ruta_completa = os.path.join(directorio, archivo)
        try:
            os.makedirs(directorio, exist_ok=True)
            with open(ruta_completa, "wb") as f:
                pickle.dump(self, f)
        except (IOError, pickle.PicklingError) as e:
            raise PersistenciaException(es_lectura=False, causa_original=e)

    @staticmethod
    def cargar_estado(directorio: str, archivo: str) -> 'BibliotecaService':
        """
        Carga (deserializa) el estado del servicio desde el disco.
        """
        ruta_completa = os.path.join(directorio, archivo)
        if not os.path.exists(ruta_completa):
            raise PersistenciaException(es_lectura=True, causa_original=FileNotFoundError(f"No existe {ruta_completa}"))
            
        try:
            with open(ruta_completa, "rb") as f:
                servicio_cargado = pickle.load(f)
            
            if not isinstance(servicio_cargado, BibliotecaService):
                raise TypeError("El archivo no contiene una instancia de BibliotecaService")
                
            return servicio_cargado
        except (IOError, pickle.UnpicklingError, TypeError) as e:
            raise PersistenciaException(es_lectura=True, causa_original=e)