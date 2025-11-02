¡Claro que sí\! Un buen `README.md` es fundamental para cualquier proyecto.

Basándome en el excelente `README.md` de tu proyecto `python_forestacion` y toda la lógica del `python_biblioteca` que hemos construido, he creado este documento completo para tu nuevo proyecto.

-----

# Sistema de Gestión de Biblioteca (PythonBiblioteca)

[](https://www.python.org/downloads/)
[](LICENSE)
[](https://www.python.org/dev/peps/pep-0008/)

Sistema integral para la gestión de bibliotecas que demuestra la implementación de múltiples patrones de diseño de software (Factory, Singleton, Observer, Strategy) con un enfoque profesional y educativo.

-----

## Tabla de Contenidos

  - [Contexto del Dominio](#contexto-del-dominio)
  - [Características Principales](#características-principales)
  - [Arquitectura del Sistema](#arquitectura-del-sistema)
  - [Patrones de Diseño Implementados](#patrones-de-diseño-implementados)
  - [Requisitos del Sistema](#requisitos-del-sistema)
  - [Instalación](#instalación)
  - [Uso del Sistema](#uso-del-sistema)
  - [Estructura del Proyecto](#estructura-del-proyecto)
  - [Módulos del Sistema](#módulos-del-sistema)
  - [Documentación Técnica](#documentación-técnica)
  - [Testing y Validación](#testing-y-validación)
  - [Contribución](#contribución)
  - [Licencia](#licencia)

-----

## Contexto del Dominio

### Problema que Resuelve

El sistema **PythonBiblioteca** aborda los desafíos clave en la gestión de una biblioteca, que incluyen:

1.  **Control de inventario manual**: Dificultad para saber qué recursos (libros, revistas) están disponibles, prestados o vencidos.
2.  **Gestión de socios propensa a errores**: Registros de socios en sistemas obsoletos o en papel.
3.  **Cálculo de multas inconsistente**: Aplicación de diferentes reglas de multas de forma manual y subjetiva.
4.  **Falta de seguimiento proactivo**: Los socios olvidan las fechas de vencimiento y la biblioteca no tiene un sistema para notificarles.
5.  **Pérdida de datos**: Riesgo de perder todos los registros de préstamos y socios.

### Actores del Sistema

  - **Socio**: Miembro registrado que solicita préstamos y devuelve recursos.
  - **Bibliotecario**: Empleado que gestiona el inventario, registra socios y procesa préstamos/devoluciones. Actúa también como **Observer** para auditoría.
  - **Sistema de Vencimientos**: Actor no humano (Thread) que verifica préstamos vencidos y notifica al sistema.

### Flujo de Operaciones Típico

```
1. REGISTRO --> Bibliotecario registra Socios y Recursos (vía Factory)
2. PRÉSTAMO --> Un Socio solicita un Recurso. El Bibliotecario lo registra.
3. NOTIFICACIÓN --> El sistema (Observable) notifica al Bibliotecario (Observer) sobre el préstamo.
4. MONITOREO --> El Sistema de Vencimientos (Thread) revisa periódicamente los préstamos.
5. VENCIMIENTO --> El Thread detecta un préstamo vencido y notifica (Observer).
6. DEVOLUCIÓN --> El Socio devuelve el Recurso.
7. MULTA --> El sistema (usando Strategy) calcula la multa si aplica.
8. PERSISTENCIA --> El estado completo del sistema se guarda en disco.
```

-----

## Características Principales

### 1\. Gestión de Recursos (Patrón Factory)

  - **Creación dinámica** de múltiples tipos de recursos usando `RecursoFactory`.
      - **Libro**: Con título, autor, e isbn.
      - **Revista**: Con título, editorial, e issn.
  - Extensible para agregar nuevos tipos (ej. Mapas, CDs) sin modificar el código cliente.

### 2\. Gestión de Socios y Préstamos

  - Registro de **Socios** con validación de DNI único.
  - Sistema de **Préstamos** que vincula a un `Socio` con un `Recurso`.
  - **Validación de disponibilidad**: El sistema lanza `RecursoNoDisponibleException` si se intenta prestar un recurso ya prestado.
  - Actualización automática del estado del recurso (`DISPONIBLE` \<-\> `PRESTADO`).

### 3\. Notificaciones (Patrón Observer)

  - **Notificación de Eventos de Negocio**: `BibliotecaService` actúa como **Observable**, notificando a los `Observers` (como `Bibliotecario`) sobre eventos de `PRESTAMO` y `DEVOLUCION`.
  - **Detección de Vencimientos (Thread)**: `ControlVencimientosTask` se ejecuta en un hilo separado, actúa como **Observable** y notifica a los `Observers` cuando detecta un `VENCIMIENTO`.

### 4\. Cálculo de Multas (Patrón Strategy)

  - **Algoritmos Intercambiables**: El `BibliotecaService` actúa como **Contexto** y delega el cálculo de multas a una familia de algoritmos (`CalculoMultaStrategy`).
  - **Estrategias Concretas:**
      - `CalculoMultaPorDia`: Calcula `días_retraso * tarifa_diaria`.
      - `CalculoMultaTarifaFija`: Calcula una `tarifa_fija` única si existe retraso.
  - El cambio de política de multas se hace dinámicamente (`set_calculo_multa_strategy`) sin alterar el servicio.

### 5\. Visualización de Datos (Patrón Singleton y Registry)

  - **Instancia Única**: `RecursoServiceRegistry` se implementa como un **Singleton** thread-safe para garantizar un único punto de registro.
  - **Despacho Polimórfico**: El **Registry** mapea tipos de recursos (`Libro`, `Revista`) a sus servicios de visualización (`LibroService`, `RevistaService`).
  - Elimina la necesidad de `if/isinstance` en el código cliente al llamar a `registry.mostrar_detalle(recurso)`.

### 6\. Persistencia de Datos

  - **Serialización con Pickle**: El sistema puede guardar su estado completo (todos los socios, recursos y préstamos activos) en un archivo binario (`data/biblioteca.dat`).
  - **Recuperación de Datos**: El sistema puede cargar su estado desde el archivo al iniciar, permitiendo la continuidad entre sesiones.
  - Manejo de excepciones robusto con `PersistenciaException`.

-----

## Arquitectura del Sistema

### Principios Arquitectónicos

El sistema está diseñado siguiendo principios SOLID:

  - **Single Responsibility**: Las entidades (`Libro`, `Socio`) solo contienen datos. Los servicios (`BibliotecaService`) contienen lógica de negocio. Los patrones (`RecursoFactory`) encapsulan lógica de creación.
  - **Open/Closed**: El sistema está abierto a extensión (nuevos tipos de `Recurso`, nuevas `CalculoMultaStrategy`) pero cerrado a modificación (no es necesario cambiar `BibliotecaService` para añadir una nueva estrategia).
  - **Liskov Substitution**: `Libro` y `Revista` son sustituibles como `Recurso`.
  - **Dependency Inversion**: `BibliotecaService` depende de la abstracción `CalculoMultaStrategy`, no de una implementación concreta.

### Separación de Capas

```
+----------------------------------+
|        PRESENTACIÓN              |
|  (main.py - Demostración CLI)    |
+----------------------------------+
                |
                v
+----------------------------------+
|      SERVICIO DE NEGOCIO         |
|  (BibliotecaService)             |
+----------------------------------+
                |
                v
+----------------------------------+
|      SERVICIOS DE DOMINIO        |
|  (SocioService, Registry)        |
+----------------------------------+
                |
                v
+----------------------------------+
|          ENTIDADES               |
|  (Libro, Socio, Prestamo)        |
+----------------------------------+
                |
                v
+----------------------------------+
|      PATRONES / TAREAS           |
| (Factory, Strategy, Observer)    |
+----------------------------------+
```

### Inyección de Dependencias

El sistema utiliza inyección de dependencias (manual) para el Patrón Strategy:

```python
# El servicio (Contexto) recibe la estrategia
biblioteca_service = BibliotecaService()
estrategia_por_dia = CalculoMultaPorDia(TARIFA_MULTA_POR_DIA)

# Inyectando la estrategia
biblioteca_service.set_calculo_multa_strategy(estrategia_por_dia)

# ...más tarde, se cambia la estrategia dinámicamente...
estrategia_fija = CalculoMultaTarifaFija(TARIFA_MULTA_FIJA)
biblioteca_service.set_calculo_multa_strategy(estrategia_fija)
```

-----

## Patrones de Diseño Implementados

### 1\. Singleton (con Registry)

**Ubicación**: `python_biblioteca/servicios/recursos/recurso_service_registry.py`

**Problema que resuelve**: Garantizar una única instancia del registro de servicios de recursos, para tener un punto de acceso global y consistente para el mapeo de tipos.

**Implementación**:

```python
class RecursoServiceRegistry:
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
```

**Uso en el sistema**:
Se accede en `main.py` para mostrar detalles.

```python
# El Registry se inicializa automáticamente como Singleton
registry = RecursoServiceRegistry.get_instance()
registry.mostrar_detalle(libro)
```

-----

### 2\. Factory Method

**Ubicación**: `python_biblioteca/patrones/factory/recurso_factory.py`

**Problema que resuelve**: Encapsular la lógica de creación de diferentes tipos de `Recurso` (`Libro`, `Revista`), permitiendo al cliente crear objetos solo especificando un `tipo` string.

**Implementación**:

```python
class RecursoFactory:
    
    @staticmethod
    def _crear_libro(**kwargs: Any) -> Recurso:
        # ... lógica para crear Libro
    
    @staticmethod
    def _crear_revista(**kwargs: Any) -> Recurso:
        # ... lógica para crear Revista

    @staticmethod
    def crear_recurso(tipo: str, **kwargs: Any) -> Recurso:
        """
        Método Factory principal.
        """
        factories = {
            "libro": RecursoFactory._crear_libro,
            "revista": RecursoFactory._crear_revista
        }

        creador_func = factories.get(tipo.lower())
        
        if creador_func is None:
            raise ValueError(f"Tipo de recurso desconocido: '{tipo}'. ")
        
        return creador_func(**kwargs)
```

**Uso en el sistema**:
Se usa en `main.py` para poblar el inventario.

```python
recurso_factory = RecursoFactory()
libro = recurso_factory.crear_recurso(
    tipo="libro",
    titulo="Cien Años de Soledad",
    autor="Gabriel García Márquez",
    isbn="978-030735044X"
)
```

-----

### 3\. Observer

**Ubicación**: `python_biblioteca/patrones/observer/`

**Problema que resuelve**: Desacoplar los servicios principales (`BibliotecaService`, `ControlVencimientosTask`) de los componentes que necesitan ser notificados (como un `Bibliotecario` auditor).

**Implementación (Interfaces)**:

```python
# observable.py
class Observable(Generic[T], ABC):
    def __init__(self):
        self._observadores: List[Observer[T]] = []

    def add_observer(self, observador: Observer[T]) -> None:
        # ...
        
    def notify_observers(self, evento: T) -> None:
        for observador in list(self._observadores):
            observador.actualizar(evento)

# observer.py
class Observer(Generic[T], ABC):
    @abstractmethod
    def actualizar(self, evento: T) -> None:
        pass
```

**Uso en el sistema**:

1.  **Sujeto 1**: `BibliotecaService` hereda de `Observable` y notifica en `realizar_prestamo` y `_cerrar_prestamo`.
2.  **Sujeto 2**: `ControlVencimientosTask` hereda de `Observable` y notifica en `run` cuando detecta vencimientos.
3.  **Observador**: `Bibliotecario` hereda de `Observer` e implementa `actualizar` para imprimir un log de auditoría.

-----

### 4\. Strategy

**Ubicación**: `python_biblioteca/patrones/strategy/`

**Problema que resuelve**: Permitir que el algoritmo de cálculo de multas sea intercambiable en tiempo de ejecución (ej. de "por día" a "tarifa fija") sin modificar el `BibliotecaService`.

**Implementación (Interfaz y Estrategias)**:

```python
# calculo_multa_strategy.py
class CalculoMultaStrategy(ABC):
    @abstractmethod
    def calcular_multa(self, prestamo: 'Prestamo', fecha_devolucion: datetime) -> float:
        pass

# calculo_multa_por_dia.py
class CalculoMultaPorDia(CalculoMultaStrategy):
    def __init__(self, tarifa_por_dia: float):
        self._tarifa_por_dia = tarifa_por_dia

    def calcular_multa(self, prestamo: 'Prestamo', fecha_devolucion: datetime) -> float:
        # ... lógica de (días de retraso * tarifa) ...

# calculo_multa_tarifa_fija.py
class CalculoMultaTarifaFija(CalculoMultaStrategy):
    def __init__(self, tarifa_fija: float):
        self._tarifa_fija = tarifa_fija

    def calcular_multa(self, prestamo: 'Prestamo', fecha_devolucion: datetime) -> float:
        if fecha_devolucion.date() > prestamo.fecha_vencimiento.date():
            return self._tarifa_fija
        return 0.0
```

**Uso en el sistema (Contexto)**:
`BibliotecaService` actúa como el contexto que mantiene y utiliza la estrategia:

```python
class BibliotecaService(Observable[EventoPrestamo]):
    def __init__(self):
        # ...
        self._calculo_multa_strategy: Optional[CalculoMultaStrategy] = None

    def set_calculo_multa_strategy(self, strategy: CalculoMultaStrategy) -> None:
        self._calculo_multa_strategy = strategy

    def procesar_devolucion_y_calcular_multa(self, ...) -> float:
        # ...
        multa = 0.0
        if self._calculo_multa_strategy:
            # Delega el cálculo a la estrategia activa
            multa = self._calculo_multa_strategy.calcular_multa(prestamo, fecha_devolucion)
        # ...
        return multa
```

-----

## Requisitos del Sistema

### Requisitos de Software

  - **Python 3.9** o superior.
  - **Módulos Estándar**: Solo biblioteca estándar de Python (sin dependencias externas).

### Requisitos de Hardware

  - **RAM**: Mínimo 256 MB.
  - **Disco**: 10 MB libres (para el código y los archivos `.dat` de persistencia).

-----

## Instalación

1.  **Clonar el Repositorio** (o descargar los archivos).
2.  **Ejecutar Sistema**:
    ```bash
    python main.py
    ```

**Salida esperada de `main.py`**:

```
======================================================================
--- SISTEMA DE GESTIÓN DE BIBLIOTECA - DEMOSTRACIÓN COMPLETA ---
======================================================================

======================================================================
--- MÓDULO: PERSISTENCIA (CARGA INICIAL) ---
======================================================================
ADVERTENCIA: No se pudo cargar estado previo: Error: No se pudo cargar el estado de la biblioteca. (Detalle: [Errno 2] No such file or directory: 'data/biblioteca.dat')
Iniciando un sistema nuevo (base de datos vacía).

======================================================================
--- HU-004: MÓDULO: GESTIÓN DE SOCIOS ---
======================================================================
Socio registrado: Ana Torres (DNI: 12345678)
Socio registrado: Carlos Ruiz (DNI: 87654321)
[INFO] Error esperado: Ya existe un socio con el DNI 12345678

======================================================================
--- HU-001 & HU-002: MÓDULO: GESTIÓN DE RECURSOS (FACTORY) ---
======================================================================
Recurso (Libro) creado vía Factory: Cien Años de Soledad
Recurso (Revista) creado vía Factory: National Geographic

======================================================================
--- HU-003: VISUALIZAR DETALLES (SINGLETON Y REGISTRY) ---
======================================================================
[RecursoServiceRegistry] Singleton inicializado y servicios registrados.
Detalle de recursos (vía Registry):
[Libro] Título: Cien Años de Soledad | Autor: Gabriel García Márquez | ISBN: 978-030735044X
[Revista] Título: National Geographic | Editorial: NG Society | ISSN: 0027-9358

... (ejecución de préstamos, observers, strategy y persistencia) ...

======================================================================
--- EJEMPLO COMPLETADO EXITOSAMENTE ---
======================================================================
```

-----

## Uso del Sistema

### Ejemplo Básico (Préstamo)

```python
from python_biblioteca.servicios.negocio.biblioteca_service import BibliotecaService
from python_biblioteca.patrones.factory.recurso_factory import RecursoFactory

# Iniciar servicios
biblio_service = BibliotecaService()
factory = RecursoFactory()

# Registrar socio y recurso
biblio_service.add_socio(Socio(dni=111, nombre="Juan"))
libro = factory.crear_recurso(tipo="libro", titulo="El Aleph", autor="Borges", isbn="123")
biblio_service.add_recurso(libro)

# Realizar préstamo
try:
    prestamo = biblio_service.realizar_prestamo(
        dni_socio=111,
        recurso_id=libro.id,
        dias_prestamo=15
    )
    print(f"Préstamo realizado. Vence: {prestamo.fecha_vencimiento.date()}")
except BibliotecaException as e:
    print(f"Error: {e.get_user_message()}")
```

### Sistema de Vencimientos (Observer)

```python
import time
from threading import Thread
from python_biblioteca.tareas_programadas.control_vencimientos_task import ControlVencimientosTask
from python_biblioteca.entidades.usuarios.bibliotecario import Bibliotecario

# ... (asumiendo que biblio_service existe) ...

# 1. Crear el Observer
auditor = Bibliotecario(dni=999, nombre="Auditor")

# 2. Crear el Observable (Task)
control_task = ControlVencimientosTask(biblio_service)

# 3. Suscribir el Observer al Observable
control_task.add_observer(auditor)

# 4. Iniciar el Thread
task_thread = Thread(target=control_task.run, daemon=True)
task_thread.start()

print("Monitoreando vencimientos por 5 segundos...")
time.sleep(5)
control_task.detener()
```

### Cambio de Estrategia de Multas

```python
from python_biblioteca.patrones.strategy.impl.calculo_multa_por_dia import CalculoMultaPorDia
from python_biblioteca.patrones.strategy.impl.calculo_multa_tarifa_fija import CalculoMultaTarifaFija
from datetime import datetime, timedelta

# ... (asumiendo que biblio_service y un prestamo_vencido existen) ...

# 1. Establecer Estrategia A
estrategia_dia = CalculoMultaPorDia(tarifa_por_dia=50.0)
biblio_service.set_calculo_multa_strategy(estrategia_dia)

fecha_tardia = datetime.now() + timedelta(days=3)
multa_A = biblio_service.procesar_devolucion_y_calcular_multa(prestamo_vencido.id, fecha_tardia)
print(f"Multa A (Por Día): ${multa_A}") # Ej: $150.0

# 2. Establecer Estrategia B
# ... (prestar el libro de nuevo) ...
estrategia_fija = CalculoMultaTarifaFija(tarifa_fija=300.0)
biblio_service.set_calculo_multa_strategy(estrategia_fija)

multa_B = biblio_service.procesar_devolucion_y_calcular_multa(nuevo_prestamo.id, fecha_tardia)
print(f"Multa B (Tarifa Fija): ${multa_B}") # Ej: $300.0
```

-----

## Estructura del Proyecto

```
python_biblioteca/
|
+-- main.py                          # Punto de entrada y demostración
+-- README.md                        # Este archivo
+-- .gitignore
|
+-- data/                            # Directorio para datos persistidos
|   +-- biblioteca.dat               # Archivo de estado serializado
|
+-- python_biblioteca/               # Paquete principal
    |
    +-- __init__.py
    +-- constantes.py                # Constantes y Enums (EstadoRecurso)
    |
    +-- entidades/                   # Objetos de dominio (DTOs)
    |   +-- negocio/
    |   |   +-- prestamo.py          # Entidad Prestamo
    |   +-- recursos/
    |   |   +-- recurso.py           # Clase base abstracta Recurso
    |   |   +-- libro.py             # Entidad Libro
    |   |   +-- revista.py           # Entidad Revista
    |   +-- usuarios/
    |       +-- socio.py             # Entidad Socio
    |       +-- bibliotecario.py     # Entidad Bibliotecario (es un Observer)
    |
    +-- excepciones/                 # Excepciones personalizadas
    |   +-- biblioteca_exception.py  # Excepción base
    |   +-- mensajes_exception.py    # Mensajes de error centralizados
    |   +-- persistencia_exception.py
    |   +-- recurso_no_disponible_exception.py
    |   +-- recurso_no_encontrado_exception.py
    |   +-- socio_no_encontrado_exception.py
    |
    +-- patrones/                    # Implementaciones de patrones
    |   +-- factory/
    |   |   +-- recurso_factory.py   # Patrón Factory Method
    |   +-- observer/
    |   |   +-- observable.py        # Clase base Observable
    |   |   +-- observer.py          # Interfaz Observer
    |   |   +-- eventos/             # DTOs para notificaciones
    |   |       +-- evento_prestamo.py
    |   |       +-- tipo_evento_prestamo.py
    |   +-- strategy/
    |       +-- calculo_multa_strategy.py # Interfaz Strategy
    |       +-- impl/
    |           +-- calculo_multa_por_dia.py
    |           +-- calculo_multa_tarifa_fija.py
    |
    +-- servicios/                   # Lógica de negocio
    |   +-- negocio/
    |   |   +-- biblioteca_service.py # Orquestador principal (Context, Observable)
    |   +-- recursos/
    |   |   +-- recurso_service.py    # Interfaz para Registry
    |   |   +-- libro_service.py      # Implementación para Libros
    |   |   +-- revista_service.py    # Implementación para Revistas
    |   |   +-- recurso_service_registry.py # Patrón Singleton y Registry
    |   +-- usuarios/
    |       +-- socio_service.py      # Lógica de negocio de Socios
    |
    +-- tareas_programadas/
        +-- control_vencimientos_task.py # Thread y Observable para vencimientos
```

-----

## Módulos del Sistema

### Módulo: `entidades`

**Responsabilidad**: Objetos de dominio puros (DTOs). Solo contienen datos, propiedades y validación básica en `__init__`.

  - **Clases principales**: `Recurso`, `Libro`, `Revista`, `Socio`, `Bibliotecario`, `Prestamo`.

### Módulo: `servicios`

**Responsabilidad**: Lógica de negocio del sistema. Orquestan operaciones sobre las entidades.

  - **Clases principales**:
      - `BibliotecaService`: El orquestador central. Maneja las listas de entidades, procesa préstamos/devoluciones y actúa como Contexto (Strategy) y Sujeto (Observer).
      - `SocioService`: Encapsula la lógica de registro y búsqueda de socios.
      - `RecursoServiceRegistry`: El Singleton/Registry para servicios de recursos.

### Módulo: `patrones`

**Responsabilidad**: Implementaciones genéricas y reutilizables de los patrones de diseño.

  - **Patrones incluidos**: `Factory`, `Observer`, `Strategy`.

### Módulo: `tareas_programadas`

**Responsabilidad**: Lógica concurrente (Threads) para tareas de fondo.

  - **Clases principales**: `ControlVencimientosTask`, que se ejecuta en un hilo separado para buscar préstamos vencidos y actuar como un **Observable**.

### Módulo: `excepciones`

**Responsabilidad**: Definir excepciones de dominio personalizadas.

  - **Jerarquía**: `BibliotecaException` es la base.
  - **Excepciones**: `RecursoNoDisponibleException`, `SocioNoEncontradoException`, `PersistenciaException`.

-----

## Documentación Técnica

### Convenciones de Código

  - **PEP 8 Compliance**: El código sigue el estándar PEP 8.
  - **Nombres**: `snake_case` para variables/métodos, `PascalCase` para clases.
  - **Constantes**: `UPPER_SNAKE_CASE` en `constantes.py`.
  - **Docstrings**: Estilo Google (con `Args:`, `Returns:`, `Raises:`).
  - **Type Hints**: Se utiliza tipado estático en todas las firmas de métodos.

### Configuración de Constantes

Todas las constantes (tarifas, días de préstamo, nombres de archivos) están centralizadas en `python_biblioteca/constantes.py`.

```python
# python_biblioteca/constantes.py
DIAS_PRESTAMO_LIBRO = 15
TARIFA_MULTA_POR_DIA = 50.0
TARIFA_MULTA_FIJA = 300.0
INTERVALO_CONTROL_VENCIMIENTOS = 3.0
ARCHIVO_PERSISTENCIA = "biblioteca.dat"
```

### Manejo de Excepciones

El `main.py` envuelve la lógica principal en un `try...except` para capturar `BibliotecaException` y otros errores, asegurando una salida controlada.

```python
try:
    # ... lógica principal ...
    biblioteca_service.realizar_prestamo(dni_inexistente, id_recurso)
except SocioNoEncontradoException as e:
    print(f"Error: {e.get_user_message()}")
    print(f"DNI no encontrado: {e.dni}")
except RecursoNoDisponibleException as e:
    print(f"Error: {e.get_user_message()}")
    print(f"Recurso no disponible: {e.recurso.titulo}")
except BibliotecaException as e:
    print(f"Error de negocio: {e.get_user_message()}")
except Exception as e:
    print(f"Error crítico: {e}")
```

-----

## Testing y Validación

### Ejecución del Sistema Completo

El archivo `main.py` sirve como un *script de prueba de integración* que valida el flujo completo del sistema y la correcta implementación de todos los patrones.

### Casos de Prueba (Demostrados en `main.py`)

1.  **Caso 1: `RecursoNoDisponibleException`**

      - `main.py` presta el "Cien Años de Soledad" a Ana.
      - Inmediatamente intenta prestar el *mismo libro* a Carlos.
      - El sistema captura correctamente la `RecursoNoDisponibleException`.

2.  **Caso 2: Detección de Vencimientos (Observer)**

      - `main.py` modifica la fecha de vencimiento de un préstamo para que esté vencido.
      - Inicia `ControlVencimientosTask` en un Thread.
      - La salida de la consola muestra que el hilo detecta el vencimiento y el `Bibliotecario` (Observer) imprime el log de auditoría.

3.  **Caso 3: Cambio de Estrategia de Multas (Strategy)**

      - `main.py` establece la estrategia `CalculoMultaPorDia` y calcula una multa (ej. $350.0).
      - Luego, establece la estrategia `CalculoMultaTarifaFija` y calcula otra multa sobre un préstamo diferente (ej. $300.0).
      - Esto demuestra que el `BibliotecaService` no se modifica y la lógica de cálculo es intercambiable.

-----

## Contribución

### Cómo Agregar un Nuevo Tipo de Recurso (ej. "Mapa")

Para extender el sistema (principio Abierto/Cerrado), sigue estos pasos:

1.  **Definir Constantes** (en `constantes.py`)

    ```python
    DIAS_PRESTAMO_MAPA = 5
    ```

2.  **Crear Entidad** (en `entidades/recursos/mapa.py`)

    ```python
    from python_biblioteca.entidades.recursos.recurso import Recurso
    class Mapa(Recurso):
        def __init__(self, titulo: str, region: str):
            super().__init__(titulo)
            self._region = region
        # ... (propiedades para region) ...
    ```

3.  **Crear Servicio** (en `servicios/recursos/mapa_service.py`)

    ```python
    from python_biblioteca.servicios.recursos.recurso_service import RecursoService
    class MapaService(RecursoService):
        def mostrar_detalle(self, recurso: 'Mapa') -> None:
            print(f"[Mapa] Título: {recurso.titulo} | Región: {recurso.region}")
    ```

4.  **Registrar en Registry** (en `servicios/recursos/recurso_service_registry.py`)

    ```python
    # Importar Mapa y MapaService
    from python_biblioteca.entidades.recursos.mapa import Mapa
    from python_biblioteca.servicios.recursos.mapa_service import MapaService

    class RecursoServiceRegistry:
        def _inicializar_registry(self):
            # ...
            self._mapa_service = MapaService()
            # ...
            self._mostrar_detalle_handlers = {
                Libro: self._libro_service.mostrar_detalle,
                Revista: self._revista_service.mostrar_detalle,
                Mapa: self._mapa_service.mostrar_detalle
            }
            # ...
    ```

5.  **Registrar en Factory** (en `patrones/factory/recurso_factory.py`)

    ```python
    # Importar Mapa
    from python_biblioteca.entidades.recursos.mapa import Mapa

    class RecursoFactory:
        @staticmethod
        def _crear_mapa(**kwargs: Any) -> Recurso:
             return Mapa(titulo=kwargs['titulo'], region=kwargs['region'])

        @staticmethod
        def crear_recurso(tipo: str, **kwargs: Any) -> Recurso:
            factories = {
                "libro": RecursoFactory._crear_libro,
                "revista": RecursoFactory._crear_revista,
                "mapa": RecursoFactory._crear_mapa
            }
            # ... (el resto del método funciona igual)
    ```

6.  **Usar el Nuevo Recurso**

    ```python
    mapa = recurso_factory.crear_recurso("mapa", titulo="Mapa de Mendoza", region="Cuyo")
    ```

-----

## Licencia

Este proyecto es de código abierto y está disponible bajo la licencia MIT.