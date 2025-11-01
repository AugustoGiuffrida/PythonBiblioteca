import threading
import time
from datetime import datetime
from typing import TYPE_CHECKING

# Patrones
from python_biblioteca.patrones.observer.observable import Observable
from python_biblioteca.patrones.observer.eventos.evento_prestamo import EventoPrestamo
from python_biblioteca.patrones.observer.eventos.tipo_evento_prestamo import TipoEventoPrestamo

# Constantes
from python_biblioteca.constantes import (
    INTERVALO_CONTROL_VENCIMIENTOS,
    THREAD_JOIN_TIMEOUT
)

if TYPE_CHECKING:
    from python_biblioteca.servicios.negocio.biblioteca_service import BibliotecaService

class ControlVencimientosTask(Observable[EventoPrestamo]):
    """
    Tarea programada (Thread) que verifica préstamos vencidos.
    
    Implementa el patrón Observable (HU-008) para notificar
    a los Observers (ej. Bibliotecario) cuando encuentra un
    préstamo vencido.
    """

    def __init__(self, biblioteca_service: 'BibliotecaService'):
        """
        Inicializa la tarea.

        Args:
            biblioteca_service (BibliotecaService): Acceso al servicio
                principal para leer la lista de préstamos.
        """
        super().__init__()
        
        self._biblioteca_service = biblioteca_service
        self._nombre = "ControlVencimientosThread"
        
        self.daemon = True # Es un thread daemon
        self._ejecutando = threading.Event()
        self._ejecutando.set() # Inicia en estado "corriendo"

    def run(self) -> None:
        """
        Punto de entrada del thread.
        Verifica vencimientos en un bucle.
        """
        print(f"[{self._nombre}] Iniciando control de vencimientos...")
        
        while self._ejecutando.is_set():
            try:
                print(f"[{self._nombre}] Verificando vencimientos...")
                
                fecha_actual = datetime.now()
                prestamos_activos = self._biblioteca_service.get_prestamos_activos()
                
                if not prestamos_activos:
                    print(f"[{self._nombre}] No hay préstamos activos para revisar.")
                
                for prestamo in prestamos_activos:
                    # HU-008 Criterio 5
                    if fecha_actual.date() > prestamo.fecha_vencimiento.date():
                        
                        print(f"[{self._nombre}] ¡Préstamo VENCIDO detectado! (ID: {prestamo.id})")
                        
                        # Notificar a los Observers (HU-008 Criterio 6)
                        evento = EventoPrestamo(
                            TipoEventoPrestamo.VENCIMIENTO, 
                            prestamo
                        )
                        self.notify_observers(evento)
                
                # Esperar intervalo (método interruptible)
                self._ejecutando.wait(INTERVALO_CONTROL_VENCIMIENTOS)

            except Exception as e:
                print(f"[{self._nombre}] Error inesperado en bucle: {e}", file=sys.stderr)
                # Evitamos que un error mate el hilo
                
        print(f"[{self._nombre}] Detenido.")

    def detener(self) -> None:
        """
        Señaliza al thread que debe detenerse.
        """
        print(f"[{self._nombre}] Solicitando detención...")
        self._ejecutando.clear()