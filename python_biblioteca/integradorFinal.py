"""
INTEGRADOR FINAL - CONSOLIDACION COMPLETA DEL PROYECTO
============================================================================
Directorio raiz: /home/altair/Documentos/diseñoSistemas/PythonBiblioteca/python_biblioteca/
Fecha de generacion: 2025-11-04 18:09:50
Total de archivos integrados: 45
Total de directorios procesados: 17
============================================================================
"""

# ==============================================================================
# TABLA DE CONTENIDOS
# ==============================================================================

# DIRECTORIO: .
#   1. __init__.py
#   2. constantes.py
#
# DIRECTORIO: entidades
#   3. __init__.py
#
# DIRECTORIO: entidades/negocio
#   4. __init__.py
#   5. prestamo.py
#
# DIRECTORIO: entidades/recursos
#   6. __init__.py
#   7. libro.py
#   8. recurso.py
#   9. revista.py
#
# DIRECTORIO: entidades/usuarios
#   10. __init__.py
#   11. bibliotecario.py
#   12. socio.py
#
# DIRECTORIO: excepciones
#   13. __init__.py
#   14. biblioteca_exception.py
#   15. mensajes_exception.py
#   16. persistencia_exception.py
#   17. recurso_no_disponible_exception.py
#   18. recurso_no_encontrado_exception.py
#   19. socio_no_encontrado_exception.py
#
# DIRECTORIO: patrones
#   20. __init__.py
#
# DIRECTORIO: patrones/factory
#   21. __init__.py
#   22. recurso_factory.py
#
# DIRECTORIO: patrones/observer
#   23. __init__.py
#   24. observable.py
#   25. observer.py
#
# DIRECTORIO: patrones/observer/eventos
#   26. __init__.py
#   27. evento_prestamo.py
#   28. tipo_evento_prestamo.py
#
# DIRECTORIO: patrones/strategy
#   29. __init__.py
#   30. calculo_multa_strategy.py
#
# DIRECTORIO: patrones/strategy/impl
#   31. __init__.py
#   32. calculo_multa_por_dia.py
#   33. calculo_multa_tarifa_fija.py
#
# DIRECTORIO: servicios
#   34. __init__.py
#
# DIRECTORIO: servicios/negocio
#   35. __init__.py
#   36. biblioteca_service.py
#
# DIRECTORIO: servicios/recursos
#   37. __init__.py
#   38. libro_service.py
#   39. recurso_service.py
#   40. recurso_service_registry.py
#   41. revista_service.py
#
# DIRECTORIO: servicios/usuarios
#   42. __init__.py
#   43. socio_service.py
#
# DIRECTORIO: tareas_programadas
#   44. __init__.py
#   45. control_vencimientos_task.py
#



################################################################################
# DIRECTORIO: .
################################################################################

# ==============================================================================
# ARCHIVO 1/45: __init__.py
# Directorio: .
# Ruta completa: /home/altair/Documentos/diseñoSistemas/PythonBiblioteca/python_biblioteca/__init__.py
# ==============================================================================



# ==============================================================================
# ARCHIVO 2/45: constantes.py
# Directorio: .
# Ruta completa: /home/altair/Documentos/diseñoSistemas/PythonBiblioteca/python_biblioteca/constantes.py
# ==============================================================================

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


################################################################################
# DIRECTORIO: entidades
################################################################################

# ==============================================================================
# ARCHIVO 3/45: __init__.py
# Directorio: entidades
# Ruta completa: /home/altair/Documentos/diseñoSistemas/PythonBiblioteca/python_biblioteca/entidades/__init__.py
# ==============================================================================




################################################################################
# DIRECTORIO: entidades/negocio
################################################################################

# ==============================================================================
# ARCHIVO 4/45: __init__.py
# Directorio: entidades/negocio
# Ruta completa: /home/altair/Documentos/diseñoSistemas/PythonBiblioteca/python_biblioteca/entidades/negocio/__init__.py
# ==============================================================================



# ==============================================================================
# ARCHIVO 5/45: prestamo.py
# Directorio: entidades/negocio
# Ruta completa: /home/altair/Documentos/diseñoSistemas/PythonBiblioteca/python_biblioteca/entidades/negocio/prestamo.py
# ==============================================================================

import uuid
from datetime import datetime
from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from python_biblioteca.entidades.usuarios.socio import Socio
    from python_biblioteca.entidades.recursos.recurso import Recurso

class Prestamo:
    """
    Entidad que representa un préstamo activo.
    Vincula un Socio con un Recurso.
    """
    def __init__(self, socio: 'Socio', recurso: 'Recurso', fecha_prestamo: datetime, fecha_vencimiento: datetime):
        """
        Inicializa un Préstamo.

        Args:
            socio (Socio): El socio que realiza el préstamo.
            recurso (Recurso): El recurso prestado.
            fecha_prestamo (datetime): Fecha y hora en que se realiza.
            fecha_vencimiento (datetime): Fecha y hora límite para devolver.
        """
        self._id = uuid.uuid4()
        self._socio = socio
        self._recurso = recurso
        self._fecha_prestamo = fecha_prestamo
        self._fecha_vencimiento = fecha_vencimiento

    @property
    def id(self) -> uuid.UUID:
        """Obtiene el ID único del préstamo."""
        return self._id

    @property
    def socio(self) -> 'Socio':
        """Obtiene el Socio del préstamo."""
        return self._socio

    @property
    def recurso(self) -> 'Recurso':
        """Obtiene el Recurso del préstamo."""
        return self._recurso

    @property
    def fecha_prestamo(self) -> datetime:
        """Obtiene la fecha en que se realizó el préstamo."""
        return self._fecha_prestamo

    @property
    def fecha_vencimiento(self) -> datetime:
        """Obtiene la fecha de vencimiento."""
        return self._fecha_vencimiento
    
    @fecha_vencimiento.setter
    def fecha_vencimiento(self, value: datetime) -> None:
        """Establece la fecha de vencimiento (para demos)."""
        self._fecha_vencimiento = value

    def __str__(self) -> str:
        return (f"Prestamo[{self._id}] (Socio: {self._socio.dni} "
                f"-> Recurso: {self._recurso.id} | "
                f"Vence: {self._fecha_vencimiento.date()})")


################################################################################
# DIRECTORIO: entidades/recursos
################################################################################

# ==============================================================================
# ARCHIVO 6/45: __init__.py
# Directorio: entidades/recursos
# Ruta completa: /home/altair/Documentos/diseñoSistemas/PythonBiblioteca/python_biblioteca/entidades/recursos/__init__.py
# ==============================================================================



# ==============================================================================
# ARCHIVO 7/45: libro.py
# Directorio: entidades/recursos
# Ruta completa: /home/altair/Documentos/diseñoSistemas/PythonBiblioteca/python_biblioteca/entidades/recursos/libro.py
# ==============================================================================

from python_biblioteca.entidades.recursos.recurso import Recurso

class Libro(Recurso):
    """
    Entidad concreta para un Libro.
    Hereda de Recurso.
    """
    def __init__(self, titulo: str, autor: str, isbn: str):
        """
        Inicializa un Libro.

        Args:
            titulo (str): Título del libro.
            autor (str): Autor del libro.
            isbn (str): Código ISBN.
        """
        super().__init__(titulo)
        if not autor:
            raise ValueError("El autor no puede estar vacío")
        
        self._autor = autor
        self._isbn = isbn

    @property
    def autor(self) -> str:
        """Obtiene el autor del libro."""
        return self._autor
    
    @property
    def isbn(self) -> str:
        """Obtiene el ISBN del libro."""
        return self._isbn

    def __str__(self) -> str:
        return f"Libro: '{self.titulo}' por {self.autor} (ISBN: {self.isbn})"

# ==============================================================================
# ARCHIVO 8/45: recurso.py
# Directorio: entidades/recursos
# Ruta completa: /home/altair/Documentos/diseñoSistemas/PythonBiblioteca/python_biblioteca/entidades/recursos/recurso.py
# ==============================================================================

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

# ==============================================================================
# ARCHIVO 9/45: revista.py
# Directorio: entidades/recursos
# Ruta completa: /home/altair/Documentos/diseñoSistemas/PythonBiblioteca/python_biblioteca/entidades/recursos/revista.py
# ==============================================================================

from python_biblioteca.entidades.recursos.recurso import Recurso

class Revista(Recurso):
    """
    Entidad concreta para una Revista.
    Hereda de Recurso.
    """
    def __init__(self, titulo: str, editorial: str, issn: str):
        """
        Inicializa una Revista.

        Args:
            titulo (str): Título de la revista.
            editorial (str): Editorial de la revista.
            issn (str): Código ISSN.
        """
        super().__init__(titulo)
        if not editorial:
            raise ValueError("La editorial no puede estar vacía")
        
        self._editorial = editorial
        self._issn = issn

    @property
    def editorial(self) -> str:
        """Obtiene la editorial de la revista."""
        return self._editorial
    
    @property
    def issn(self) -> str:
        """Obtiene el ISSN de la revista."""
        return self._issn

    def __str__(self) -> str:
        return f"Revista: '{self.titulo}' por {self.editorial} (ISSN: {self.issn})"


################################################################################
# DIRECTORIO: entidades/usuarios
################################################################################

# ==============================================================================
# ARCHIVO 10/45: __init__.py
# Directorio: entidades/usuarios
# Ruta completa: /home/altair/Documentos/diseñoSistemas/PythonBiblioteca/python_biblioteca/entidades/usuarios/__init__.py
# ==============================================================================



# ==============================================================================
# ARCHIVO 11/45: bibliotecario.py
# Directorio: entidades/usuarios
# Ruta completa: /home/altair/Documentos/diseñoSistemas/PythonBiblioteca/python_biblioteca/entidades/usuarios/bibliotecario.py
# ==============================================================================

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

# ==============================================================================
# ARCHIVO 12/45: socio.py
# Directorio: entidades/usuarios
# Ruta completa: /home/altair/Documentos/diseñoSistemas/PythonBiblioteca/python_biblioteca/entidades/usuarios/socio.py
# ==============================================================================

class Socio:
    """
    Entidad que representa a un miembro de la biblioteca.
    """
    def __init__(self, dni: int, nombre: str):
        if not dni or dni <= 0:
            raise ValueError("El DNI debe ser un número positivo.")
        if not nombre:
            raise ValueError("El nombre no puede estar vacío.")
            
        self._dni = dni
        self._nombre = nombre
        self._multas_acumuladas = 0.0

    @property
    def dni(self) -> int:
        """Obtiene el DNI (ID único) del socio."""
        return self._dni
    
    @property
    def nombre(self) -> str:
        """Obtiene el nombre del socio."""
        return self._nombre
    
    def agregar_multa(self, monto: float):
        """Añade un monto al total de multas del socio."""
        if monto > 0:
            self._multas_acumuladas += monto
            
    def get_multas_acumuladas(self) -> float:
        """Obtiene el total de multas pendientes."""
        return self._multas_acumuladas

    def __str__(self) -> str:
        return f"Socio: {self._nombre} (DNI: {self._dni}) - Multas: ${self._multas_acumuladas:.2f}"


################################################################################
# DIRECTORIO: excepciones
################################################################################

# ==============================================================================
# ARCHIVO 13/45: __init__.py
# Directorio: excepciones
# Ruta completa: /home/altair/Documentos/diseñoSistemas/PythonBiblioteca/python_biblioteca/excepciones/__init__.py
# ==============================================================================



# ==============================================================================
# ARCHIVO 14/45: biblioteca_exception.py
# Directorio: excepciones
# Ruta completa: /home/altair/Documentos/diseñoSistemas/PythonBiblioteca/python_biblioteca/excepciones/biblioteca_exception.py
# ==============================================================================

class BibliotecaException(Exception):
    """
    Excepción base para todos los errores de dominio
    en el sistema de gestión de biblioteca.
    """

    def __init__(self, mensaje_usuario: str, mensaje_tecnico: str = ""):
        super().__init__(mensaje_usuario)
        self._mensaje_usuario = mensaje_usuario
        self._mensaje_tecnico = mensaje_tecnico

    def get_user_message(self) -> str:
        """Obtiene el mensaje orientado al usuario."""
        return self._mensaje_usuario
    
    def get_technical_message(self) -> str:
        """Obtiene el mensaje técnico para logs."""
        return self._mensaje_tecnico or self._mensaje_usuario

# ==============================================================================
# ARCHIVO 15/45: mensajes_exception.py
# Directorio: excepciones
# Ruta completa: /home/altair/Documentos/diseñoSistemas/PythonBiblioteca/python_biblioteca/excepciones/mensajes_exception.py
# ==============================================================================

# Mensajes de Recursos
MSG_USER_RECURSO_NO_DISPONIBLE = "Error: El recurso no está disponible."
MSG_TECH_RECURSO_NO_DISPONIBLE = "Se intentó prestar un recurso con estado PRESTADO o RESERVADO."

MSG_USER_RECURSO_NO_ENCONTRADO = "Error: El recurso solicitado no existe."
MSG_TECH_RECURSO_NO_ENCONTRADO = "El ID del recurso no se encontró en la colección."

# Mensajes de Socios
MSG_USER_SOCIO_NO_ENCONTRADO = "Error: El socio no está registrado."
MSG_TECH_SOCIO_NO_ENCONTRADO = "El DNI del socio no se encontró en la colección."

# Mensajes de Persistencia
MSG_USER_PERSISTENCIA_ESCRITURA = "Error: No se pudo guardar el estado de la biblioteca."
MSG_USER_PERSISTENCIA_LECTURA = "Error: No se pudo cargar el estado de la biblioteca."
MSG_TECH_PERSISTENCIA_ERROR = "Ocurrió un error de I/O o Pickle."

# ==============================================================================
# ARCHIVO 16/45: persistencia_exception.py
# Directorio: excepciones
# Ruta completa: /home/altair/Documentos/diseñoSistemas/PythonBiblioteca/python_biblioteca/excepciones/persistencia_exception.py
# ==============================================================================

from python_biblioteca.excepciones.biblioteca_exception import BibliotecaException
from python_biblioteca.excepciones.mensajes_exception import (
    MSG_USER_PERSISTENCIA_LECTURA,
    MSG_USER_PERSISTENCIA_ESCRITURA,
    MSG_TECH_PERSISTENCIA_ERROR
)

class PersistenciaException(BibliotecaException):
    """
    Lanzada cuando ocurre un error durante la serialización (pickle)
    o la lectura/escritura de un archivo. (HU-011, HU-012)
    """
    
    def __init__(self, es_lectura: bool = False, causa_original: Exception = None):
        
        mensaje_usuario = (MSG_USER_PERSISTENCIA_LECTURA 
                           if es_lectura 
                           else MSG_USER_PERSISTENCIA_ESCRITURA)
        
        mensaje_tecnico = str(causa_original) or MSG_TECH_PERSISTENCIA_ERROR
        
        super().__init__(mensaje_usuario, mensaje_tecnico)
        self._causa_original = causa_original

    def get_causa_original(self) -> Exception:
        return self._causa_original

# ==============================================================================
# ARCHIVO 17/45: recurso_no_disponible_exception.py
# Directorio: excepciones
# Ruta completa: /home/altair/Documentos/diseñoSistemas/PythonBiblioteca/python_biblioteca/excepciones/recurso_no_disponible_exception.py
# ==============================================================================

from python_biblioteca.excepciones.biblioteca_exception import BibliotecaException
from python_biblioteca.excepciones.mensajes_exception import (
    MSG_USER_RECURSO_NO_DISPONIBLE,
    MSG_TECH_RECURSO_NO_DISPONIBLE
)
from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from python_biblioteca.entidades.recursos.recurso import Recurso

class RecursoNoDisponibleException(BibliotecaException):
    """
    Lanzada cuando se intenta prestar un recurso que
    no está en estado DISPONIBLE. (HU-005)
    """
    
    def __init__(self, recurso: 'Recurso'):
        super().__init__(MSG_USER_RECURSO_NO_DISPONIBLE, MSG_TECH_RECURSO_NO_DISPONIBLE)
        self._recurso = recurso

    @property
    def recurso(self) -> 'Recurso':
        return self._recurso

# ==============================================================================
# ARCHIVO 18/45: recurso_no_encontrado_exception.py
# Directorio: excepciones
# Ruta completa: /home/altair/Documentos/diseñoSistemas/PythonBiblioteca/python_biblioteca/excepciones/recurso_no_encontrado_exception.py
# ==============================================================================

from python_biblioteca.excepciones.biblioteca_exception import BibliotecaException
from python_biblioteca.excepciones.mensajes_exception import (
    MSG_USER_RECURSO_NO_ENCONTRADO,
    MSG_TECH_RECURSO_NO_ENCONTRADO
)

class RecursoNoEncontradoException(BibliotecaException):
    """Lanzada cuando un ID de recurso no se encuentra."""
    
    def __init__(self, recurso_id: str):
        super().__init__(MSG_USER_RECURSO_NO_ENCONTRADO, MSG_TECH_RECURSO_NO_ENCONTRADO)
        self._recurso_id = recurso_id

    @property
    def recurso_id(self) -> str:
        return self._recurso_id

# ==============================================================================
# ARCHIVO 19/45: socio_no_encontrado_exception.py
# Directorio: excepciones
# Ruta completa: /home/altair/Documentos/diseñoSistemas/PythonBiblioteca/python_biblioteca/excepciones/socio_no_encontrado_exception.py
# ==============================================================================

from python_biblioteca.excepciones.biblioteca_exception import BibliotecaException
from python_biblioteca.excepciones.mensajes_exception import (
    MSG_USER_SOCIO_NO_ENCONTRADO,
    MSG_TECH_SOCIO_NO_ENCONTRADO
)

class SocioNoEncontradoException(BibliotecaException):
    """
    Lanzada cuando un DNI de socio no se encuentra. (FE-002)
    """
    
    def __init__(self, dni: int):
        super().__init__(MSG_USER_SOCIO_NO_ENCONTRADO, MSG_TECH_SOCIO_NO_ENCONTRADO)
        self._dni = dni

    @property
    def dni(self) -> int:
        return self._dni


################################################################################
# DIRECTORIO: patrones
################################################################################

# ==============================================================================
# ARCHIVO 20/45: __init__.py
# Directorio: patrones
# Ruta completa: /home/altair/Documentos/diseñoSistemas/PythonBiblioteca/python_biblioteca/patrones/__init__.py
# ==============================================================================




################################################################################
# DIRECTORIO: patrones/factory
################################################################################

# ==============================================================================
# ARCHIVO 21/45: __init__.py
# Directorio: patrones/factory
# Ruta completa: /home/altair/Documentos/diseñoSistemas/PythonBiblioteca/python_biblioteca/patrones/factory/__init__.py
# ==============================================================================



# ==============================================================================
# ARCHIVO 22/45: recurso_factory.py
# Directorio: patrones/factory
# Ruta completa: /home/altair/Documentos/diseñoSistemas/PythonBiblioteca/python_biblioteca/patrones/factory/recurso_factory.py
# ==============================================================================

from typing import Any
from python_biblioteca.entidades.recursos.recurso import Recurso
from python_biblioteca.entidades.recursos.libro import Libro
from python_biblioteca.entidades.recursos.revista import Revista

class RecursoFactory:
    """
    Implementa el patrón Factory (como Static Factory) para
    encapsular la lógica de creación de diferentes tipos de Recurso.
    (HU-001, HU-002)
    """

    @staticmethod
    def _crear_libro(**kwargs: Any) -> Recurso:
        """Crea un Libro a partir de kwargs."""
        try:
            return Libro(
                titulo=kwargs['titulo'],
                autor=kwargs['autor'],
                isbn=kwargs['isbn']
            )
        except KeyError as e:
            raise ValueError(f"Falta el argumento requerido para Libro: {e}")

    @staticmethod
    def _crear_revista(**kwargs: Any) -> Recurso:
        """Crea una Revista a partir de kwargs."""
        try:
            return Revista(
                titulo=kwargs['titulo'],
                editorial=kwargs['editorial'],
                issn=kwargs['issn']
            )
        except KeyError as e:
            raise ValueError(f"Falta el argumento requerido para Revista: {e}")

    @staticmethod
    def crear_recurso(tipo: str, **kwargs: Any) -> Recurso:
        """
        Método Factory principal.
        Crea un recurso basado en 'tipo' y argumentos dinámicos.
        
        Args:
            tipo (str): El tipo de recurso (ej. "libro", "revista").
            **kwargs: Argumentos específicos (ej. autor, isbn, etc.).
        
        Returns:
            Recurso: Una instancia del recurso concreto.
        
        Raises:
            ValueError: Si el 'tipo' es desconocido o faltan argumentos.
        """
        
        factories = {
            "libro": RecursoFactory._crear_libro,
            "revista": RecursoFactory._crear_revista
        }

        creador_func = factories.get(tipo.lower())
        
        if creador_func is None:
            raise ValueError(f"Tipo de recurso desconocido: '{tipo}'. "
                             f"Tipos válidos: {list(factories.keys())}")
        
        # Llama a la función _crear correspondiente (ej. _crear_libro)
        return creador_func(**kwargs)


################################################################################
# DIRECTORIO: patrones/observer
################################################################################

# ==============================================================================
# ARCHIVO 23/45: __init__.py
# Directorio: patrones/observer
# Ruta completa: /home/altair/Documentos/diseñoSistemas/PythonBiblioteca/python_biblioteca/patrones/observer/__init__.py
# ==============================================================================



# ==============================================================================
# ARCHIVO 24/45: observable.py
# Directorio: patrones/observer
# Ruta completa: /home/altair/Documentos/diseñoSistemas/PythonBiblioteca/python_biblioteca/patrones/observer/observable.py
# ==============================================================================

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

# ==============================================================================
# ARCHIVO 25/45: observer.py
# Directorio: patrones/observer
# Ruta completa: /home/altair/Documentos/diseñoSistemas/PythonBiblioteca/python_biblioteca/patrones/observer/observer.py
# ==============================================================================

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


################################################################################
# DIRECTORIO: patrones/observer/eventos
################################################################################

# ==============================================================================
# ARCHIVO 26/45: __init__.py
# Directorio: patrones/observer/eventos
# Ruta completa: /home/altair/Documentos/diseñoSistemas/PythonBiblioteca/python_biblioteca/patrones/observer/eventos/__init__.py
# ==============================================================================



# ==============================================================================
# ARCHIVO 27/45: evento_prestamo.py
# Directorio: patrones/observer/eventos
# Ruta completa: /home/altair/Documentos/diseñoSistemas/PythonBiblioteca/python_biblioteca/patrones/observer/eventos/evento_prestamo.py
# ==============================================================================

from typing import Optional, TYPE_CHECKING
from python_biblioteca.patrones.observer.eventos.tipo_evento_prestamo import TipoEventoPrestamo

if TYPE_CHECKING:
    from python_biblioteca.entidades.negocio.prestamo import Prestamo

class EventoPrestamo:
    """
    Representa un evento de negocio ocurrido en la biblioteca.
    Este es el objeto "payload" que se pasa a los Observers.
    """
    
    def __init__(self, tipo_evento: TipoEventoPrestamo, prestamo: Optional['Prestamo'] = None, mensaje: str = ""):
        """
        Inicializa el evento.

        Args:
            tipo_evento (TipoEventoPrestamo): El tipo de evento (ej. PRESTAMO).
            prestamo (Optional[Prestamo]): El préstamo asociado, si aplica.
            mensaje (str): Un mensaje descriptivo opcional.
        """
        self._tipo_evento = tipo_evento
        self._prestamo = prestamo
        self._mensaje = mensaje
    
    @property
    def tipo_evento(self) -> TipoEventoPrestamo:
        return self._tipo_evento

    @property
    def prestamo(self) -> Optional['Prestamo']:
        return self._prestamo

    @property
    def mensaje(self) -> str:
        return self._mensaje

# ==============================================================================
# ARCHIVO 28/45: tipo_evento_prestamo.py
# Directorio: patrones/observer/eventos
# Ruta completa: /home/altair/Documentos/diseñoSistemas/PythonBiblioteca/python_biblioteca/patrones/observer/eventos/tipo_evento_prestamo.py
# ==============================================================================

from enum import Enum, auto

class TipoEventoPrestamo(Enum):
    """
    Tipos de eventos de negocio que pueden ser observados.
    (HU-007, HU-008)
    """
    PRESTAMO = auto()
    DEVOLUCION = auto()
    VENCIMIENTO = auto()
    RECURSO_AGREGADO = auto()
    SOCIO_REGISTRADO = auto()


################################################################################
# DIRECTORIO: patrones/strategy
################################################################################

# ==============================================================================
# ARCHIVO 29/45: __init__.py
# Directorio: patrones/strategy
# Ruta completa: /home/altair/Documentos/diseñoSistemas/PythonBiblioteca/python_biblioteca/patrones/strategy/__init__.py
# ==============================================================================



# ==============================================================================
# ARCHIVO 30/45: calculo_multa_strategy.py
# Directorio: patrones/strategy
# Ruta completa: /home/altair/Documentos/diseñoSistemas/PythonBiblioteca/python_biblioteca/patrones/strategy/calculo_multa_strategy.py
# ==============================================================================

from abc import ABC, abstractmethod
from datetime import datetime
from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from python_biblioteca.entidades.negocio.prestamo import Prestamo

class CalculoMultaStrategy(ABC):
    """
    Interfaz (Strategy) que define la operación para calcular
    la multa de un préstamo devuelto con retraso.
    (HU-009, HU-010)
    """

    @abstractmethod
    def calcular_multa(
        self,
        prestamo: 'Prestamo',
        fecha_devolucion: datetime
    ) -> float:
        """
        Calcula la multa basada en el préstamo y la fecha de devolución.

        Args:
            prestamo (Prestamo): El préstamo que se está cerrando.
            fecha_devolucion (datetime): La fecha real de devolución.

        Returns:
            float: El monto de la multa (0.0 si no hay multa).
        """
        pass


################################################################################
# DIRECTORIO: patrones/strategy/impl
################################################################################

# ==============================================================================
# ARCHIVO 31/45: __init__.py
# Directorio: patrones/strategy/impl
# Ruta completa: /home/altair/Documentos/diseñoSistemas/PythonBiblioteca/python_biblioteca/patrones/strategy/impl/__init__.py
# ==============================================================================



# ==============================================================================
# ARCHIVO 32/45: calculo_multa_por_dia.py
# Directorio: patrones/strategy/impl
# Ruta completa: /home/altair/Documentos/diseñoSistemas/PythonBiblioteca/python_biblioteca/patrones/strategy/impl/calculo_multa_por_dia.py
# ==============================================================================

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

# ==============================================================================
# ARCHIVO 33/45: calculo_multa_tarifa_fija.py
# Directorio: patrones/strategy/impl
# Ruta completa: /home/altair/Documentos/diseñoSistemas/PythonBiblioteca/python_biblioteca/patrones/strategy/impl/calculo_multa_tarifa_fija.py
# ==============================================================================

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


################################################################################
# DIRECTORIO: servicios
################################################################################

# ==============================================================================
# ARCHIVO 34/45: __init__.py
# Directorio: servicios
# Ruta completa: /home/altair/Documentos/diseñoSistemas/PythonBiblioteca/python_biblioteca/servicios/__init__.py
# ==============================================================================




################################################################################
# DIRECTORIO: servicios/negocio
################################################################################

# ==============================================================================
# ARCHIVO 35/45: __init__.py
# Directorio: servicios/negocio
# Ruta completa: /home/altair/Documentos/diseñoSistemas/PythonBiblioteca/python_biblioteca/servicios/negocio/__init__.py
# ==============================================================================



# ==============================================================================
# ARCHIVO 36/45: biblioteca_service.py
# Directorio: servicios/negocio
# Ruta completa: /home/altair/Documentos/diseñoSistemas/PythonBiblioteca/python_biblioteca/servicios/negocio/biblioteca_service.py
# ==============================================================================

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


################################################################################
# DIRECTORIO: servicios/recursos
################################################################################

# ==============================================================================
# ARCHIVO 37/45: __init__.py
# Directorio: servicios/recursos
# Ruta completa: /home/altair/Documentos/diseñoSistemas/PythonBiblioteca/python_biblioteca/servicios/recursos/__init__.py
# ==============================================================================



# ==============================================================================
# ARCHIVO 38/45: libro_service.py
# Directorio: servicios/recursos
# Ruta completa: /home/altair/Documentos/diseñoSistemas/PythonBiblioteca/python_biblioteca/servicios/recursos/libro_service.py
# ==============================================================================

from typing import TYPE_CHECKING
from python_biblioteca.servicios.recursos.recurso_service import RecursoService

if TYPE_CHECKING:
    from python_biblioteca.entidades.recursos.libro import Libro

class LibroService(RecursoService):
    """
    Servicio concreto para la lógica de negocio de Libros.
    (Implementa la HU-003 para Libros)
    """
    
    def mostrar_detalle(self, recurso: 'Libro') -> None:
        """
        Muestra los detalles específicos de un Libro.
        """
        print(f"[Libro] Título: {recurso.titulo} | "
              f"Autor: {recurso.autor} | "
              f"ISBN: {recurso.isbn}")

# ==============================================================================
# ARCHIVO 39/45: recurso_service.py
# Directorio: servicios/recursos
# Ruta completa: /home/altair/Documentos/diseñoSistemas/PythonBiblioteca/python_biblioteca/servicios/recursos/recurso_service.py
# ==============================================================================

from abc import ABC, abstractmethod
from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from python_biblioteca.entidades.recursos.recurso import Recurso

class RecursoService(ABC):
    """
    Interfaz (Strategy) que define la operación para mostrar
    los detalles de un tipo específico de Recurso.
    (Usado por el Registry - HU-003)
    """

    @abstractmethod
    def mostrar_detalle(self, recurso: 'Recurso') -> None:
        """
        Muestra en consola los detalles específicos de un recurso.

        Args:
            recurso (Recurso): El recurso a detallar.
        """
        pass

# ==============================================================================
# ARCHIVO 40/45: recurso_service_registry.py
# Directorio: servicios/recursos
# Ruta completa: /home/altair/Documentos/diseñoSistemas/PythonBiblioteca/python_biblioteca/servicios/recursos/recurso_service_registry.py
# ==============================================================================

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

# ==============================================================================
# ARCHIVO 41/45: revista_service.py
# Directorio: servicios/recursos
# Ruta completa: /home/altair/Documentos/diseñoSistemas/PythonBiblioteca/python_biblioteca/servicios/recursos/revista_service.py
# ==============================================================================

from typing import TYPE_CHECKING
from python_biblioteca.servicios.recursos.recurso_service import RecursoService

if TYPE_CHECKING:
    from python_biblioteca.entidades.recursos.revista import Revista

class RevistaService(RecursoService):
    """
    Servicio concreto para la lógica de negocio de Revistas.
    (Implementa la HU-003 para Revistas)
    """
    
    def mostrar_detalle(self, recurso: 'Revista') -> None:
        """
        Muestra los detalles específicos de una Revista.
        """
        print(f"[Revista] Título: {recurso.titulo} | "
              f"Editorial: {recurso.editorial} | "
              f"ISSN: {recurso.issn}")


################################################################################
# DIRECTORIO: servicios/usuarios
################################################################################

# ==============================================================================
# ARCHIVO 42/45: __init__.py
# Directorio: servicios/usuarios
# Ruta completa: /home/altair/Documentos/diseñoSistemas/PythonBiblioteca/python_biblioteca/servicios/usuarios/__init__.py
# ==============================================================================



# ==============================================================================
# ARCHIVO 43/45: socio_service.py
# Directorio: servicios/usuarios
# Ruta completa: /home/altair/Documentos/diseñoSistemas/PythonBiblioteca/python_biblioteca/servicios/usuarios/socio_service.py
# ==============================================================================

from typing import TYPE_CHECKING
from python_biblioteca.entidades.usuarios.socio import Socio
from python_biblioteca.excepciones.socio_no_encontrado_exception import SocioNoEncontradoException

if TYPE_CHECKING:
    from python_biblioteca.servicios.negocio.biblioteca_service import BibliotecaService

class SocioService:
    """
    Servicio de negocio para operaciones relacionadas
    con la entidad Socio. (HU-004)
    """

    def __init__(self, biblioteca_service: 'BibliotecaService'):
        """
        Inicializa el servicio.
        
        Args:
            biblioteca_service (BibliotecaService): Referencia al servicio
                principal que contiene la lista de socios.
        """
        # Este servicio DELEGA el almacenamiento al servicio principal
        self._biblioteca_service = biblioteca_service

    def registrar_socio(self, dni: int, nombre: str) -> Socio:
        """
        Crea y registra un nuevo socio en el sistema.
        
        Args:
            dni (int): DNI del socio.
            nombre (str): Nombre del socio.
            
        Returns:
            Socio: La entidad Socio creada.
            
        Raises:
            ValueError: Si el DNI ya existe.
        """
        # Validación de duplicados (HU-004 Criterio 2)
        if self._biblioteca_service.get_socio(dni) is not None:
            raise ValueError(f"Ya existe un socio con el DNI {dni}")
            
        # Crear la entidad
        nuevo_socio = Socio(dni=dni, nombre=nombre)
        
        # Almacenar en el servicio principal
        self._biblioteca_service.add_socio(nuevo_socio)
        
        return nuevo_socio

    def buscar_socio(self, dni: int) -> Socio:
        """
        Busca un socio por DNI.
        
        Returns:
            Socio: La entidad Socio.
            
        Raises:
            SocioNoEncontradoException: Si el DNI no existe.
        """
        socio = self._biblioteca_service.get_socio(dni)
        if socio is None:
            raise SocioNoEncontradoException(dni=dni)
        return socio


################################################################################
# DIRECTORIO: tareas_programadas
################################################################################

# ==============================================================================
# ARCHIVO 44/45: __init__.py
# Directorio: tareas_programadas
# Ruta completa: /home/altair/Documentos/diseñoSistemas/PythonBiblioteca/python_biblioteca/tareas_programadas/__init__.py
# ==============================================================================



# ==============================================================================
# ARCHIVO 45/45: control_vencimientos_task.py
# Directorio: tareas_programadas
# Ruta completa: /home/altair/Documentos/diseñoSistemas/PythonBiblioteca/python_biblioteca/tareas_programadas/control_vencimientos_task.py
# ==============================================================================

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


"""
Punto de entrada principal del Sistema de Gestión de Biblioteca (PythonBiblioteca).

Este script demuestra la implementación y orquestación de todos los
patrones de diseño y servicios definidos en el proyecto, siguiendo
las Historias de Usuario (HU) proporcionadas.

Ejecución:
    python main.py
"""

import sys
import time
from datetime import datetime, timedelta
from threading import Thread

# --- Constantes ---
from python_biblioteca.constantes import (
    DIAS_PRESTAMO_LIBRO,
    TARIFA_MULTA_POR_DIA,
    TARIFA_MULTA_FIJA,
    THREAD_JOIN_TIMEOUT,
    DIRECTORIO_DATA,
    ARCHIVO_PERSISTENCIA
)

# --- Entidades ---
from python_biblioteca.entidades.recursos.libro import Libro
from python_biblioteca.entidades.recursos.revista import Revista
from python_biblioteca.entidades.usuarios.socio import Socio
from python_biblioteca.entidades.usuarios.bibliotecario import Bibliotecario

# --- Servicios (Lógica de Negocio) ---
from python_biblioteca.servicios.negocio.biblioteca_service import BibliotecaService
from python_biblioteca.servicios.usuarios.socio_service import SocioService

# --- Patrones ---
from python_biblioteca.patrones.factory.recurso_factory import RecursoFactory
from python_biblioteca.servicios.recursos.recurso_service_registry import RecursoServiceRegistry
from python_biblioteca.patrones.strategy.impl.calculo_multa_por_dia import CalculoMultaPorDia
from python_biblioteca.patrones.strategy.impl.calculo_multa_tarifa_fija import CalculoMultaTarifaFija

# --- Tareas Programadas (Observer) ---
from python_biblioteca.tareas_programadas.control_vencimientos_task import ControlVencimientosTask

# --- Excepciones ---
from python_biblioteca.excepciones.biblioteca_exception import BibliotecaException
from python_biblioteca.excepciones.recurso_no_disponible_exception import RecursoNoDisponibleException
from python_biblioteca.excepciones.socio_no_encontrado_exception import SocioNoEncontradoException
from python_biblioteca.excepciones.persistencia_exception import PersistenciaException


def _print_header(title: str):
    """Helper para imprimir un encabezado de sección."""
    print("\n" + "=" * 70)
    print(f"--- {title.upper()} ---")
    print("=" * 70)


def main():
    """
    Función principal de demostración del sistema.
    """
    _print_header("SISTEMA DE GESTIÓN DE BIBLIOTECA - DEMOSTRACIÓN COMPLETA")

    try:
        # ------------------------------------------------------------------
        # HU-012: Persistencia (Intento de Carga Inicial)
        # ------------------------------------------------------------------
        _print_header("Módulo: Persistencia (Carga Inicial)")
        
        biblioteca_service = None
        try:
            biblioteca_service = BibliotecaService.cargar_estado(DIRECTORIO_DATA, ARCHIVO_PERSISTENCIA)
            print(f"Sistema cargado exitosamente desde '{DIRECTORIO_DATA}/{ARCHIVO_PERSISTENCIA}'.")
            print(f"Socios cargados: {len(biblioteca_service.get_socios())}")
            print(f"Recursos cargados: {len(biblioteca_service.get_recursos())}")
        except PersistenciaException as e:
            print(f"ADVERTENCIA: No se pudo cargar estado previo: {e}")
            print("Iniciando un sistema nuevo (base de datos vacía).")
            biblioteca_service = BibliotecaService()

        # ------------------------------------------------------------------
        # HU-004: Módulo: Gestión de Socios
        # ------------------------------------------------------------------
        _print_header("HU-004: Módulo: Gestión de Socios")
        
        socio_service = SocioService(biblioteca_service)
        
        try:
            socio_ana = socio_service.registrar_socio(dni=12345678, nombre="Ana Torres")
            print(f"Socio registrado: {socio_ana.nombre} (DNI: {socio_ana.dni})")
            
            socio_carlos = socio_service.registrar_socio(dni=87654321, nombre="Carlos Ruiz")
            print(f"Socio registrado: {socio_carlos.nombre} (DNI: {socio_carlos.dni})")

            # Intentar duplicado
            socio_duplicado = socio_service.registrar_socio(dni=12345678, nombre="Ana Otra")
        
        except ValueError as e:
            print(f"[INFO] Error esperado: {e}")

        # ------------------------------------------------------------------
        # HU-001 & HU-002: Módulo: Gestión de Recursos (Factory)
        # ------------------------------------------------------------------
        _print_header("HU-001 & HU-002: Módulo: Gestión de Recursos (Factory)")
        
        recurso_factory = RecursoFactory()

        # HU-001: Crear Libro
        libro = recurso_factory.crear_recurso(
            tipo="libro",
            titulo="Cien Años de Soledad",
            autor="Gabriel García Márquez",
            isbn="978-030735044X"
        )
        biblioteca_service.add_recurso(libro)
        print(f"Recurso (Libro) creado vía Factory: {libro.titulo}")

        # HU-002: Crear Revista
        revista = recurso_factory.crear_recurso(
            tipo="revista",
            titulo="National Geographic",
            editorial="NG Society",
            issn="0027-9358"
        )
        biblioteca_service.add_recurso(revista)
        print(f"Recurso (Revista) creado vía Factory: {revista.titulo}")

        # ------------------------------------------------------------------
        # HU-003: Visualizar Detalles (Singleton y Registry)
        # ------------------------------------------------------------------
        _print_header("HU-003: Visualizar Detalles (Singleton y Registry)")
        
        # El Registry se inicializa automáticamente como Singleton
        registry = RecursoServiceRegistry.get_instance()
        
        print("Detalle de recursos (vía Registry):")
        registry.mostrar_detalle(libro)
        registry.mostrar_detalle(revista)

        # ------------------------------------------------------------------
        # HU-007: Módulo: Notificaciones (Observer)
        # ------------------------------------------------------------------
        _print_header("HU-007: Módulo: Notificaciones (Observer)")
        
        # 1. Crear el observador (Bibliotecario Auditor)
        bibliotecario_auditor = Bibliotecario(dni=999, nombre="Auditor Sistema")
        print(f"Observador '{bibliotecario_auditor.nombre}' creado.")
        
        # 2. Suscribir el observador al observable (BibliotecaService)
        biblioteca_service.add_observer(bibliotecario_auditor)
        print(f"'{bibliotecario_auditor.nombre}' suscrito a 'BibliotecaService'.")

        # ------------------------------------------------------------------
        # HU-005: Módulo: Gestión de Préstamos
        # ------------------------------------------------------------------
        _print_header("HU-005: Módulo: Gestión de Préstamos")

        # Prestamo 1 (Ana) - Exitoso
        try:
            prestamo_ana = biblioteca_service.realizar_prestamo(
                dni_socio=12345678,
                recurso_id=libro.id,
                dias_prestamo=DIAS_PRESTAMO_LIBRO
            )
            print(f"\nPréstamo exitoso para '{socio_ana.nombre}'.")
            print(f"Recurso: '{libro.titulo}' | Vence: {prestamo_ana.fecha_vencimiento.date()}")
            print(f"Estado del libro: {libro.estado.name}")

        except BibliotecaException as e:
            print(f"Error inesperado: {e}")

        # Prestamo 2 (Carlos) - Intento sobre recurso ya prestado
        print("\nIntentando prestar el mismo libro a Carlos (debe fallar)...")
        try:
            prestamo_carlos = biblioteca_service.realizar_prestamo(
                dni_socio=87654321,
                recurso_id=libro.id,
                dias_prestamo=DIAS_PRESTAMO_LIBRO
            )
        except RecursoNoDisponibleException as e:
            print(f"[INFO] Error esperado: {e}")
            
        # Prestamo 3 (Ana, Revista) - Exitoso
        try:
            prestamo_ana_revista = biblioteca_service.realizar_prestamo(
                dni_socio=12345678,
                recurso_id=revista.id,
                dias_prestamo=7 # Las revistas se prestan 7 días
            )
            print(f"\nPréstamo exitoso para '{socio_ana.nombre}'.")
            print(f"Recurso: '{revista.titulo}' | Vence: {prestamo_ana_revista.fecha_vencimiento.date()}")
            print(f"Estado de la revista: {revista.estado.name}")
        except BibliotecaException as e:
            print(f"Error inesperado: {e}")

        # ------------------------------------------------------------------
        # HU-008: Tarea programada para control de vencimientos (Observer)
        # ------------------------------------------------------------------
        _print_header("HU-008: Control de Vencimientos (Observer y Thread)")

        # Forzamos el vencimiento del préstamo de Ana (revista) para la demo
        print(f"Modificando fecha de vencimiento de '{revista.titulo}' para que esté vencido...")
        prestamo_ana_revista.fecha_vencimiento = datetime.now() - timedelta(days=2)
        print(f"Nueva fecha vencimiento: {prestamo_ana_revista.fecha_vencimiento.date()}")

        # Creamos la tarea (Observable)
        control_task = ControlVencimientosTask(biblioteca_service)
        
        # Suscribimos al auditor (Observer) a la tarea
        control_task.add_observer(bibliotecario_auditor)
        print(f"'{bibliotecario_auditor.nombre}' suscrito a 'ControlVencimientosTask'.")
        
        # Iniciamos el thread
        task_thread = Thread(target=control_task.run, daemon=True)
        task_thread.start()
        print("\nTarea de control de vencimientos iniciada en segundo plano (esperando 5 seg)...")
        
        time.sleep(5) # Dejamos que corra 5 segundos (debería ejecutarse al menos una vez)
        
        control_task.detener()
        task_thread.join(timeout=THREAD_JOIN_TIMEOUT)
        print("Tarea de control de vencimientos detenida.")

        # ------------------------------------------------------------------
        # HU-009 & HU-010: Módulo: Cálculo de Multas (Strategy)
        # ------------------------------------------------------------------
        _print_header("HU-009 & HU-010: Cálculo de Multas (Strategy)")

        # HU-009: Estrategia por Día
        print(f"\n--- Caso 1: Estrategia por Día (${TARIFA_MULTA_POR_DIA}) ---")
        estrategia_por_dia = CalculoMultaPorDia(TARIFA_MULTA_POR_DIA)
        biblioteca_service.set_calculo_multa_strategy(estrategia_por_dia)
        
        # Simulamos devolución tardía (5 días)
        fecha_devolucion_tardia = datetime.now() + timedelta(days=5)
        
        multa_dia = biblioteca_service.procesar_devolucion_y_calcular_multa(
            prestamo_id=prestamo_ana_revista.id,
            fecha_devolucion=fecha_devolucion_tardia
        )
        print(f"Devolución de '{revista.titulo}' (Vencido hace 2 días, devuelto en 5 días -> 7 días de retraso).")
        print(f"Multa calculada (Por Día): ${multa_dia}")
        print(f"Estado de la revista: {revista.estado.name}")

        # HU-010: Estrategia Tarifa Fija
        print(f"\n--- Caso 2: Estrategia Tarifa Fija (${TARIFA_MULTA_FIJA}) ---")
        estrategia_fija = CalculoMultaTarifaFija(TARIFA_MULTA_FIJA)
        biblioteca_service.set_calculo_multa_strategy(estrategia_fija)
        
        # Volvemos a prestar la revista para simular otra multa
        prestamo_revista_2 = biblioteca_service.realizar_prestamo(
            dni_socio=87654321, recurso_id=revista.id, dias_prestamo=7
        )
        # Forzamos vencimiento
        prestamo_revista_2.fecha_vencimiento = datetime.now() - timedelta(days=1) 
        
        # Simulamos devolución tardía (3 días)
        fecha_devolucion_tardia_2 = datetime.now() + timedelta(days=3)

        multa_fija = biblioteca_service.procesar_devolucion_y_calcular_multa(
            prestamo_id=prestamo_revista_2.id,
            fecha_devolucion=fecha_devolucion_tardia_2
        )
        print(f"Devolución de '{revista.titulo}' (4 días de retraso).")
        print(f"Multa calculada (Tarifa Fija): ${multa_fija}")
        print(f"Estado de la revista: {revista.estado.name}")
        
        # ------------------------------------------------------------------
        # HU-011: Persistencia (Guardado Final)
        # ------------------------------------------------------------------
        _print_header("Módulo: Persistencia (Guardado Final)")
        
        # Devolvemos el último libro para que no queden préstamos activos
        biblioteca_service.procesar_devolucion_y_calcular_multa(prestamo_ana.id, datetime.now())
        
        try:
            biblioteca_service.persistir_estado(DIRECTORIO_DATA, ARCHIVO_PERSISTENCIA)
            print(f"Estado del sistema guardado exitosamente en '{DIRECTORIO_DATA}/{ARCHIVO_PERSISTENCIA}'.")
        except PersistenciaException as e:
            print(f"ERROR: No se pudo persistir el estado: {e}", file=sys.stderr)


    except KeyboardInterrupt:
        print("\nSimulación interrumpida por el usuario.")
    except BibliotecaException as e:
        # Captura cualquier error de negocio no controlado
        print("\n" + "!" * 70, file=sys.stderr)
        print(f"ERROR DE NEGOCIO INESPERADO: {e.get_user_message()}", file=sys.stderr)
        print(f"DETALLE TÉCNICO: {e.get_technical_message()}", file=sys.stderr)
        print("!" * 70, file=sys.stderr)
        sys.exit(1)
    except Exception as e:
        # Captura cualquier error de Python
        print("\n" + "!" * 70, file=sys.stderr)
        print(f"ERROR CRÍTICO INESPERADO: {type(e).__name__}: {e}", file=sys.stderr)
        import traceback
        traceback.print_exc(file=sys.stderr)
        print("!" * 70, file=sys.stderr)
        sys.exit(1)

    _print_header("EJEMPLO COMPLETADO EXITOSAMENTE")

if __name__ == "__main__":
    main()



################################################################################
# FIN DEL INTEGRADOR FINAL
# Total de archivos: 45
# Generado: 2025-11-04 18:09:50
################################################################################
