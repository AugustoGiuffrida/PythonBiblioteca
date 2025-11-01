from threading import Lock
from typing import Dict, Type, Callable, Any, TYPE_CHECKING

# Importación de Entidades (Claves del Registry)
from python_biblioteca.entidades.recursos.recurso import Recurso
from python_biblioteca.entidades.recursos.libro import Libro
from python_biblioteca.entidades.recursos.revista import Revista

# Importación de Servicios (Valores del Registry)
from python_biblioteca.servicios.recursos.recurso_service import RecursoService
from python_biblioteca.servicios.recursos.libro_service import LibroService
from python_biblioteca.servicios.recursos.revista_service import RevistaService

if TYPE_CHECKING:
    TMostrarDatosHandler = Callable[[Recurso], None]


class RecursoServiceRegistry:
    """
    Implementa el patrón Singleton (thread-safe) (HU-003)
    
    Implementa el patrón Registry para mapear tipos de Recurso
    (Libro, Revista) a sus servicios de lógica de negocio
    correspondientes (LibroService, RevistaService).
    """
    
    # --- Implementación del Patrón Singleton ---
    
    _instance = None
    _lock = Lock()

    def __new__(cls):
        """Implementación thread-safe del Singleton."""
        if cls._instance is None:
            with cls._lock:
                if cls._instance is None:
                    cls._instance = super().__new__(cls)
                    # Se llama al init solo en la creación
                    cls._instance._inicializar_registry()
        return cls._instance

    @classmethod
    def get_instance(cls) -> 'RecursoServiceRegistry':
        """Punto de acceso global al Singleton."""
        return cls()

    # --- Implementación del Patrón Registry ---

    def _inicializar_registry(self):
        """
        Inicializa el Registry. Se llama solo una vez
        gracias al __new__ del Singleton.
        """
        # Prevenimos la re-inicialización
        if hasattr(self, '_initialized'):
            return
            
        # A. Instanciar todos los servicios UNA SOLA VEZ
        self._libro_service = LibroService()
        self._revista_service = RevistaService()

        # B. Crear los diccionarios de despacho (Handlers)
        self._mostrar_detalle_handlers: Dict[Type[Recurso], 'TMostrarDatosHandler'] = {
            Libro: self._libro_service.mostrar_detalle,
            Revista: self._revista_service.mostrar_detalle
        }
        
        self._initialized = True
        print("[RecursoServiceRegistry] Singleton inicializado y servicios registrados.")

    # --- Métodos Públicos (Interfaz del Registry) ---

    def _obtener_handler(self, recurso: Recurso, registry: Dict) -> Callable:
        """Helper para buscar un handler en un registro."""
        tipo_recurso = type(recurso)
        handler = registry.get(tipo_recurso)
        
        if handler is None:
            raise ValueError(f"No se encontró un servicio registrado "
                             f"para el tipo de recurso: {tipo_recurso.__name__}")
        return handler

    def mostrar_detalle(self, recurso: Recurso) -> None:
        """
        Despacha polimórficamente la llamada 'mostrar_detalle'
        al servicio correcto. (HU-003)
        """
        handler = self._obtener_handler(recurso, self._mostrar_detalle_handlers)
        handler(recurso)