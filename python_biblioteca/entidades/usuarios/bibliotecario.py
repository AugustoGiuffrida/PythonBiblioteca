from typing import TYPE_CHECKING
from python_biblioteca.patrones.observer.observer import Observer
from python_biblioteca.patrones.observer.eventos.tipo_evento_prestamo import TipoEventoPrestamo

if TYPE_CHECKING:
    from python_biblioteca.patrones.observer.eventos.evento_prestamo import EventoPrestamo

class Bibliotecario(Observer['EventoPrestamo']):
    """
    Entidad que representa a un empleado.
    
    Implementa el patrón Observer (HU-007) para actuar como
    auditor de eventos del sistema.
    """
    def __init__(self, dni: int, nombre: str):
        if not dni or dni <= 0:
            raise ValueError("El DNI debe ser un número positivo.")
        if not nombre:
            raise ValueError("El nombre no puede estar vacío.")
            
        self._dni = dni
        self._nombre = nombre

    @property
    def dni(self) -> int:
        """Obtiene el DNI (ID único) del bibliotecario."""
        return self._dni
    
    @property
    def nombre(self) -> str:
        """Obtiene el nombre del bibliotecario."""
        return self._nombre

    def actualizar(self, evento: 'EventoPrestamo') -> None:
        """
        Implementación del método Observer.
        Se llama cuando un Observable (BibliotecaService o ControlVencimientosTask)
        notifica un evento.
        
        Args:
            evento (EventoPrestamo): El evento ocurrido.
        """
        tipo = evento.tipo_evento.name
        
        print(f"\n--- [LOG AUDITORÍA: {self.nombre}] ---")
        print(f"  Evento recibido: {tipo}")
        
        if evento.prestamo:
            prestamo = evento.prestamo
            if tipo == TipoEventoPrestamo.PRESTAMO.name:
                print(f"  -> Socio {prestamo.socio.dni} prestó '{prestamo.recurso.titulo}'")
            elif tipo == TipoEventoPrestamo.DEVOLUCION.name:
                print(f"  -> Socio {prestamo.socio.dni} devolvió '{prestamo.recurso.titulo}'")
            elif tipo == TipoEventoPrestamo.VENCIMIENTO.name:
                print(f"  -> ¡PRÉSTAMO VENCIDO!")
                print(f"  -> Socio: {prestamo.socio.dni} ('{prestamo.socio.nombre}')")
                print(f"  -> Recurso: '{prestamo.recurso.titulo}'")
                print(f"  -> Venció en: {prestamo.fecha_vencimiento.date()}")
        
        print("------------------------------------------\n")

    def __str__(self) -> str:
        return f"Bibliotecario: {self._nombre} (DNI: {self._dni})"