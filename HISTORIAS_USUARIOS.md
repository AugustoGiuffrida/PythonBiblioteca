# Historias de Usuario - Sistema python_biblioteca

## Tabla de Contenidos

  - [Introducción](#introducción)
  - [Contexto del Negocio](#contexto-del-negocio)
  - [Actores del Sistema](#actores-del-sistema)
  - [Historias de Usuario por Módulo](#historias-de-usuario-por-módulo)
      - [Módulo: Gestión de Recursos (Libros, Revistas)](#módulo-gestión-de-recursos-libros-revistas)
      - [Módulo: Gestión de Socios y Usuarios](#módulo-gestión-de-socios-y-usuarios)
      - [Módulo: Gestión de Préstamos y Devoluciones](#módulo-gestión-de-préstamos-y-devoluciones)
      - [Módulo: Notificaciones y Tareas Programadas (Patrón Observer)](#módulo-notificaciones-y-tareas-programadas-patrón-observer)
      - [Módulo: Cálculo de Multas (Patrón Strategy)](#módulo-cálculo-de-multas-patrón-strategy)
      - [Módulo: Persistencia de Datos](#módulo-persistencia-de-datos)
  - [Casos de Uso Extendidos](#casos-de-uso-extendidos)
  - [Flujos Alternativos y Excepciones](#flujos-alternativos-y-excepciones)
  - [Criterios de Aceptación](#criterios-de-aceptación)

-----

## Introducción

Este documento describe las **historias de usuario** y **casos de uso** del sistema **python\_biblioteca**, un software para la gestión integral de préstamos de recursos en una biblioteca. Cada historia está detallada con:

  - **Narrativa** en formato estándar ("Como... quiero... para...")
  - **Criterios de aceptación** específicos
  - **Flujos principales y alternativos**
  - **Precondiciones y postcondiciones**
  - **Ejemplos de implementación**
-----

## Contexto del Negocio

### Problema de Negocio

Las bibliotecas tradicionales enfrentan desafíos en la gestión de su inventario y la relación con sus socios:

1.  **Control de inventario manual**: Dificultad para saber qué recursos (libros, revistas) están disponibles, prestados o vencidos.
2.  **Gestión de socios propensa a errores**: Registros de socios en papel o sistemas obsoletos.
3.  **Cálculo de multas inconsistente**: Aplicación de diferentes reglas de multas de forma manual y subjetiva.
4.  **Falta de seguimiento**: Los socios olvidan las fechas de vencimiento, y la biblioteca no tiene un sistema proactivo para notificarles.
5.  **Pérdida de datos**: Riesgo de perder todos los registros de préstamos y socios ante un fallo del sistema o un error humano.

### Solución Propuesta

**python\_biblioteca** digitaliza y automatiza la gestión de la biblioteca mediante:

  - Creación flexible de recursos (Libros, Revistas) usando un patrón **Factory**.
  - Gestión centralizada de socios y su historial de préstamos.
  - Sistema de Préstamos y Devoluciones que valida la disponibilidad de recursos.
  - Notificaciones automáticas de vencimientos usando un patrón **Observer** y tareas programadas.
  - Cálculo de multas flexible y configurable usando un patrón **Strategy**.
  - Persistencia de todo el estado del sistema.

### Beneficios Cuantificables

  - **Reducción de 90%** en errores de seguimiento de inventario.
  - **Ahorro de 60%** en tiempo administrativo para el cálculo de multas (automatización).
  - **Aumento de 40%** en la tasa de devolución a tiempo (gracias a notificaciones).
  - **100% de trazabilidad** (registros de préstamos y socios serializados).

-----

## Actores del Sistema

### 1\. Socio

**Descripción**: Miembro registrado de la biblioteca.
**Responsabilidades**:

  - Solicitar préstamos de recursos.
  - Devolver recursos.
  - Consultar su estado de cuenta (préstamos actuales, multas).
  - Reservar recursos (funcionalidad futura).

**Objetivos**:

  - Acceder al catálogo de recursos de forma fácil.
  - Retirar y devolver recursos eficientemente.
  - Estar al tanto de sus fechas de vencimiento.

### 2\. Bibliotecario

**Descripción**: Empleado de la biblioteca responsable de la gestión diaria.
**Responsabilidades**:

  - Registrar nuevos socios en el sistema.
  - Agregar nuevos recursos (libros, revistas) al catálogo.
  - Gestionar el proceso de préstamo y devolución.
  - Calcular y aplicar multas por retraso.
  - Consultar el estado de los recursos.

**Objetivos**:

  - Mantener la integridad del inventario y los registros de socios.
  - Brindar un servicio eficiente a los socios.
  - Asegurar el cumplimiento de las políticas de la biblioteca.

### 3\. Sistema de Vencimientos (Tarea Programada)

**Descripción**: Actor no humano (sistema concurrente/programado).
**Responsabilidades**:

  - Verificar periódicamente (ej. cada 24h) la lista de préstamos activos.
  - Identificar préstamos que han superado su fecha de vencimiento.
  - Notificar a los observadores (ej. `BibliotecaService`) sobre préstamos vencidos.

**Objetivos**:

  - Automatizar la detección de morosidad.
  - Operar de forma autónoma sin intervención manual.

-----

## Historias de Usuario por Módulo

-----

## Módulo: Gestión de Recursos (Libros, Revistas)

### HU-001: Registrar nuevo recurso (Libro) usando Factory

**Como** bibliotecario
**Quiero** registrar un nuevo libro en el sistema usando una factory
**Para** poder agregarlo al inventario y ponerlo a disposición para préstamos

#### Criterios de Aceptación

1.  ✅ Se debe utilizar el `RecursoFactory` para crear la instancia.
2.  ✅ El tipo de recurso debe ser "libro".
3.  ✅ Se deben proveer los datos específicos de un libro: `titulo`, `autor`, `isbn`.
4.  ✅ El recurso creado debe ser una instancia de `Libro` (que hereda de `Recurso`).
5.  ✅ El recurso se inicializa con estado `DISPONIBLE`.
6.  ✅ El `RecursoServiceRegistry` (Singleton) debe tener registrado un `LibroService`.

#### Precondiciones

  - El `RecursoFactory` está inicializado.

#### Postcondiciones

  - Se crea un objeto `Libro` en memoria.
  - El libro está listo para ser gestionado por `BibliotecaService`.

#### Flujo Principal

1.  Bibliotecario invoca `RecursoFactory.crear_recurso(...)`.
2.  Proporciona `tipo="libro"`, `titulo`, `autor`, `isbn`.
3.  La factory identifica el tipo y delega la creación.
4.  Sistema retorna una instancia de `Libro`.

#### Flujo Alternativo 1: Tipo de recurso inválido

1.  Si el bibliotecario provee un tipo no reconocido (ej. "mapa"), la factory lanza `ValueError`.
2.  Bibliotecario corrige el tipo e intenta nuevamente.

#### Ejemplo de Implementación

```python
from python_biblioteca.patrones.factory.recurso_factory import RecursoFactory

# La factory (puede ser obtenida como Singleton)
recurso_factory = RecursoFactory()

# Caso exitoso
try:
    libro = recurso_factory.crear_recurso(
        tipo="libro",
        titulo="Cien Años de Soledad",
        autor="Gabriel García Márquez",
        isbn="978-030735044X"
    )
    
    print(f"Recurso creado: {type(libro)}")
    print(f"Título: {libro.titulo}, ISBN: {libro.isbn}")
    
except ValueError as e:
    print(f"Error al crear recurso: {e}")

# Output:
# Recurso creado: <class 'python_biblioteca.entidades.recursos.libro.Libro'>
# Título: Cien Años de Soledad, ISBN: 978-030735044X
```

#### Métricas de Éxito

  - Tiempo de creación: \< 0.1 segundos.
  - Tasa de errores por tipo: 0% (si el tipo es "libro").

-----

### HU-002: Registrar nueva recurso (Revista) usando Factory

**Como** bibliotecario
**Quiero** registrar una nueva revista en el sistema usando una factory
**Para** agregarla al catálogo de publicaciones periódicas

#### Criterios de Aceptación

1.  ✅ Se debe utilizar el `RecursoFactory` para crear la instancia.
2.  ✅ El tipo de recurso debe ser "revista".
3.  ✅ Se deben proveer los datos específicos: `titulo`, `editorial`, `issn`.
4.  ✅ El recurso creado debe ser una instancia de `Revista`.
5.  ✅ El `RecursoServiceRegistry` debe tener registrado un `RevistaService`.

#### Ejemplo de Implementación

```python
# Asumiendo que la factory ya existe
try:
    revista = recurso_factory.crear_recurso(
        tipo="revista",
        titulo="National Geographic",
        editorial="NG Society",
        issn="0027-9358"
    )
    
    print(f"Recurso creado: {type(revista)}")
    print(f"Título: {revista.titulo}, ISSN: {revista.issn}")
    
except ValueError as e:
    print(f"Error al crear recurso: {e}")

# Output:
# Recurso creado: <class 'python_biblioteca.entidades.recursos.revista.Revista'>
# Título: National Geographic, ISSN: 0027-9358
```

-----

### HU-003: Visualizar detalles de recursos usando Service Registry

**Como** socio
**Quiero** visualizar la información detallada de cualquier recurso (libro o revista)
**Para** decidir si quiero pedirlo prestado

#### Criterios de Aceptación

1.  ✅ El sistema debe usar el `RecursoServiceRegistry` (Singleton) para obtener el servicio adecuado.
2.  ✅ El `LibroService` debe mostrar: Título, Autor, ISBN.
3.  ✅ El `RevistaService` debe mostrar: Título, Editorial, ISSN.
4.  ✅ El sistema debe identificar dinámicamente el tipo de recurso y llamar al servicio correcto.

#### Precondiciones

  - Existen `LibroService` y `RevistaService` registrados en el `RecursoServiceRegistry`.
  - Existen instancias de `Libro` y `Revista` (creadas en HU-001, HU-002).

#### Flujo Principal

1.  Socio (o Bibliotecario) tiene una referencia a un `recurso`.
2.  Invoca `RecursoServiceRegistry.get_instancia().mostrar_detalle(recurso)`.
3.  El Registry identifica `type(recurso)`.
4.  Busca el servicio asociado (ej. `LibroService`) y delega la llamada.
5.  El servicio específico imprime los detalles.

#### Ejemplo de Implementación

```python
from python_biblioteca.servicios.recursos.recurso_service_registry import RecursoServiceRegistry
from python_biblioteca.servicios.recursos.libro_service import LibroService
from python_biblioteca.servicios.recursos.revista_service import RevistaService

# Inicialización (esto ocurriría al inicio del programa)
registry = RecursoServiceRegistry.get_instancia()
registry.registrar_servicio(Libro, LibroService())
registry.registrar_servicio(Revista, RevistaService())

#... (libro y revista creados previamente) ...

print("--- Detalle del Libro ---")
registry.mostrar_detalle(libro)

print("\n--- Detalle de la Revista ---")
registry.mostrar_detalle(revista)

# Output:
# --- Detalle del Libro ---
# [Libro] Título: Cien Años de Soledad | Autor: Gabriel García Márquez | ISBN: 978-030735044X
#
# --- Detalle de la Revista ---
# [Revista] Título: National Geographic | Editorial: NG Society | ISSN: 0027-9358
```

#### Métricas de Éxito

  - Precisión de detalles: 100%
  - Tiempo de resolución del servicio: \< 0.01 segundos.

-----

## Módulo: Gestión de Socios y Usuarios

### HU-004: Registrar un nuevo Socio

**Como** bibliotecario
**Quiero** registrar un nuevo socio con su DNI y nombre
**Para** que pueda ser identificado en el sistema y realizar préstamos

#### Criterios de Aceptación

1.  ✅ El DNI (ID único) y el nombre son obligatorios.
2.  ✅ No se puede registrar un socio con un DNI duplicado.
3.  ✅ El socio se crea sin préstamos activos y sin multas.
4.  ✅ El sistema confirma el registro exitoso.

#### Precondiciones

  - `SocioService` está inicializado.

#### Postcondiciones

  - Se crea un objeto `Socio` en memoria.
  - El socio está almacenado en la lista de socios del `BibliotecaService`.

#### Ejemplo de Implementación

```python
from python_biblioteca.servicios.usuarios.socio_service import SocioService
from python_biblioteca.entidades.usuarios.socio import Socio

# Asumiendo que biblioteca_service gestiona la lista de socios
socio_service = SocioService(biblioteca_service) 

try:
    socio_nuevo = socio_service.registrar_socio(
        dni=12345678,
        nombre="Ana Torres"
    )
    print(f"Socio registrado: {socio_nuevo.nombre} (DNI: {socio_nuevo.dni})")
    
    # Intentar duplicado
    socio_duplicado = socio_service.registrar_socio(
        dni=12345678, 
        nombre="Otro Nombre"
    )

except ValueError as e:
    print(f"Error: {e}")

# Output:
# Socio registrado: Ana Torres (DNI: 12345678)
# Error: Ya existe un socio con el DNI 12345678
```

-----

## Módulo: Gestión de Préstamos y Devoluciones

### HU-005: Realizar un préstamo con validación de disponibilidad

**Como** bibliotecario
**Quiero** registrar un préstamo de un recurso a un socio
**Para** mantener un control preciso del inventario y la fecha de vencimiento

#### Criterios de Aceptación

1.  ✅ Se debe validar que el socio exista (usando `SocioService.buscar_socio`).
2.  ✅ Se debe validar que el recurso exista y esté `DISPONIBLE`.
3.  ✅ Si el recurso no está disponible (ej. `PRESTADO`), se debe lanzar `RecursoNoDisponibleException`.
4.  ✅ Al realizar el préstamo, el estado del recurso cambia a `PRESTADO`.
5.  ✅ Se crea un objeto `Prestamo` que vincula al `Socio`, el `Recurso`, `fecha_prestamo` y `fecha_vencimiento`.
6.  ✅ El `Prestamo` se agrega a la lista de préstamos activos del `BibliotecaService`.

#### Precondiciones

  - Existe un `Socio` registrado (ej. Ana Torres).
  - Existe un `Recurso` disponible (ej. Libro "Cien Años de Soledad").

#### Postcondiciones

  - Recurso cambia a `PRESTADO`.
  - Se crea un registro de `Prestamo`.

#### Flujo Principal

1.  Bibliotecario invoca `BibliotecaService.realizar_prestamo(dni_socio, id_recurso)`.
2.  Sistema busca al socio.
3.  Sistema busca el recurso.
4.  Sistema valida que `recurso.estado == DISPONIBLE`.
5.  Sistema crea `Prestamo`, actualiza `recurso.estado` y almacena el préstamo.
6.  Sistema retorna el préstamo creado.

#### Flujo Alternativo 1: Recurso no disponible

1.  Si `recurso.estado == PRESTADO`, sistema lanza `RecursoNoDisponibleException`.
2.  Bibliotecario informa al socio.

#### Ejemplo de Implementación

```python
from python_biblioteca.excepciones.recurso_no_disponible_exception import RecursoNoDisponibleException
from python_biblioteca.excepciones.socio_no_encontrado_exception import SocioNoEncontradoException
from python_biblioteca.constantes import EstadoRecurso

# Asumiendo que biblioteca_service está inicializado y tiene socios y recursos
try:
    prestamo_1 = biblioteca_service.realizar_prestamo(
        dni_socio=12345678,  # Ana Torres
        recurso_id=libro.id # ID del libro
    )
    print(f"Préstamo exitoso. Vence: {prestamo_1.fecha_vencimiento}")
    print(f"Estado del libro: {libro.estado}")

    # Intentar prestar el mismo libro de nuevo
    prestamo_2 = biblioteca_service.realizar_prestamo(
        dni_socio=12345678,
        recurso_id=libro.id
    )

except (RecursoNoDisponibleException, SocioNoEncontradoException) as e:
    print(f"Error al procesar préstamo: {e}")

# Output:
# Préstamo exitoso. Vence: 2025-11-15
# Estado del libro: EstadoRecurso.PRESTADO
# Error al procesar préstamo: ERROR 01 - El recurso (ID: ...) no está disponible para préstamo.
```

-----

### HU-006: Realizar una devolución de recurso

**Como** bibliotecario
**Quiero** registrar la devolución de un recurso prestado
**Para** actualizar su estado a `DISPONIBLE` y cerrar el préstamo

#### Criterios de Aceptación

1.  ✅ Se debe identificar el `Prestamo` activo para ese recurso.
2.  ✅ El estado del `Recurso` asociado debe cambiar de `PRESTADO` a `DISPONIBLE`.
3.  ✅ El `Prestamo` debe ser eliminado de la lista de préstamos activos.
4.  ✅ (Opcional) El `Prestamo` se mueve a un historial de préstamos completados.
5.  ✅ El sistema debe verificar si el préstamo se devolvió fuera de término (para HU-010).

#### Ejemplo de Implementación

```python
# Asumiendo que prestamo_1 de HU-005 existe
try:
    # ... (pasa el tiempo) ...
    
    devolucion_exitosa = biblioteca_service.realizar_devolucion(
        prestamo_id=prestamo_1.id
    )
    
    if devolucion_exitosa:
        print(f"Devolución exitosa.")
        print(f"Estado del libro: {libro.estado}")

except Exception as e:
    print(f"Error al devolver: {e}")

# Output:
# Devolución exitosa.
# Estado del libro: EstadoRecurso.DISPONIBLE
```

-----

## Módulo: Notificaciones y Tareas Programadas (Patrón Observer)

### HU-007: Notificar al bibliotecario cuando se realiza un préstamo (Observer)

**Como** bibliotecario (actuando como observador)
**Quiero** ser notificado inmediatamente cada vez que se registra un préstamo
**Para** mantener un log de auditoría en tiempo real

#### Criterios de Aceptación

1.  ✅ `BibliotecaService` debe implementar la interfaz `Observable`.
2.  ✅ `Bibliotecario` debe implementar la interfaz `Observer`.
3.  ✅ El `Bibliotecario` debe suscribirse al `BibliotecaService` (`add_observer`).
4.  ✅ Cuando `BibliotecaService.realizar_prestamo()` es exitoso, debe llamar a `notify_observers()`.
5.  ✅ El `Bibliotecario.update(evento)` debe recibir un `EventoPrestamo` con `TipoEventoPrestamo.PRESTAMO`.
6.  ✅ El observador (Bibliotecario) imprime un mensaje confirmando el evento.

#### Precondiciones

  - `BibliotecaService` inicializado.
  - `Bibliotecario` (observador) inicializado.

#### Flujo Principal

1.  Sistema suscribe `bibliotecario_observer` a `biblioteca_service`.
2.  Se invoca `biblioteca_service.realizar_prestamo()`.
3.  Al finalizar, `biblioteca_service` crea `EventoPrestamo(TipoEventoPrestamo.PRESTAMO, prestamo)`
4.  `biblioteca_service` invoca `notify_observers(evento)`.
5.  `bibliotecario_observer.update(evento)` se ejecuta e imprime un log.

#### Ejemplo de Implementación

```python
from python_biblioteca.entidades.usuarios.bibliotecario import Bibliotecario
from python_biblioteca.patrones.observer.eventos.tipo_evento_prestamo import TipoEventoPrestamo
from python_biblioteca.patrones.observer.eventos.evento_prestamo import EventoPrestamo

# 1. Crear el observador (Bibliotecario)
bibliotecario_auditor = Bibliotecario(dni=999, nombre="Auditor Sistema")

# 2. Suscribir el observador al observable (BibliotecaService)
biblioteca_service.add_observer(bibliotecario_auditor)

# 3. Realizar la acción que dispara el evento (prestar libro disponible)
try:
    # Devolvimos el libro en HU-006, así que está disponible
    prestamo_2 = biblioteca_service.realizar_prestamo(
        dni_socio=12345678,
        recurso_id=libro.id
    )
except Exception as e:
    print(f"Error: {e}")

# Output (El update() del Bibliotecario se dispara automáticamente):
# [OBSERVER: Auditor Sistema] Evento recibido: PRESTAMO
# -> Socio 12345678 prestó Recurso ...
```

-----

### HU-008: Tarea programada para control de vencimientos

**Como** Sistema de Vencimientos
**Quiero** ejecutar una tarea en un hilo separado para verificar préstamos vencidos
**Para** no bloquear la operación principal de la biblioteca y automatizar la detección de morosidad

#### Criterios de Aceptación

1.  ✅ `ControlVencimientosTask` debe ser ejecutable (ej. método `run()`).
2.  ✅ La tarea debe ejecutarse en un `Thread` o usando `concurrent.futures`.
3.  ✅ La tarea (simulada) se ejecuta cada X segundos (ej. 5 segundos para demo).
4.  ✅ La tarea accede a la lista de préstamos activos del `BibliotecaService`.
5.  ✅ Si `prestamo.fecha_vencimiento < datetime.now()`, lo identifica como vencido.
6.  ✅ (Opcional) Al detectar vencido, notifica a observadores (ej. `TipoEventoPrestamo.VENCIMIENTO`).

#### Precondiciones

  - `BibliotecaService` tiene préstamos activos.
  - `ControlVencimientosTask` está inicializado con acceso a `BibliotecaService`.

#### Ejemplo de Implementación

```python
import time
from threading import Thread
from python_biblioteca.tareas_programadas.control_vencimientos_task import ControlVencimientosTask

# Crear la tarea
control_task = ControlVencimientosTask(biblioteca_service)

# Crear e iniciar el hilo
task_thread = Thread(target=control_task.run, daemon=True)
task_thread.start()

print("Tarea de control de vencimientos iniciada en segundo plano...")

# Dejar correr la simulación por 10 segundos
time.sleep(10)

# Detener la tarea
control_task.detener()
print("Tarea de control de vencimientos detenida.")

# Output (simulado, asumiendo que un préstamo venció):
# Tarea de control de vencimientos iniciada en segundo plano...
# [ControlVencimientosTask] Verificando vencimientos...
# [ControlVencimientosTask] ¡Préstamo ID ... VENCIDO!
# [ControlVencimientosTask] Verificando vencimientos...
# [ControlVencimientosTask] Verificando vencimientos...
# Tarea de control de vencimientos detenida.
```

-----

## Módulo: Cálculo de Multas (Patrón Strategy)

### HU-009: Calcular multa por día de retraso (Strategy)

**Como** bibliotecario
**Quiero** calcular la multa para un préstamo devuelto con retraso, usando una tarifa por día
**Para** aplicar el cobro correcto según la política estándar

#### Criterios de Aceptación

1.  ✅ Debe existir una estrategia `CalculoMultaPorDia` que implemente `CalculoMultaStrategy`.
2.  ✅ `BibliotecaService` debe tener un método `set_calculo_multa_strategy()`.
3.  ✅ El cálculo debe ser: `(fecha_devolucion - fecha_vencimiento).days * TARIFA_POR_DIA`.
4.  ✅ Si se devuelve a tiempo, la multa debe ser 0.

#### Precondiciones

  - `BibliotecaService` está configurado con la estrategia `CalculoMultaPorDia`.
  - Un `Prestamo` es devuelto *después* de su `fecha_vencimiento`.

#### Ejemplo de Implementación

```python
from python_biblioteca.patrones.strategy.impl.calculo_multa_por_dia import CalculoMultaPorDia
from datetime import datetime, timedelta

# Configurar la estrategia en el servicio
TARIFA_DIARIA = 50.0  # $50 por día
estrategia_por_dia = CalculoMultaPorDia(TARIFA_DIARIA)
biblioteca_service.set_calculo_multa_strategy(estrategia_por_dia)

# Simular una devolución tardía
# Asumimos que prestamo_2 (de HU-007) vencía hoy
# Forzamos la fecha de devolución a 3 días en el futuro
fecha_devolucion_simulada = datetime.now() + timedelta(days=3)

# El servicio internamente usa la estrategia al procesar la devolución
multa_calculada = biblioteca_service.procesar_devolucion_y_calcular_multa(
    prestamo_id=prestamo_2.id,
    fecha_devolucion=fecha_devolucion_simulada
)

print(f"Estrategia: Por Día ({TARIFA_DIARIA})")
print(f"Multa calculada por 3 días de retraso: ${multa_calculada}")

# Output:
# Estrategia: Por Día (50.0)
# Multa calculada por 3 días de retraso: $150.0
```

-----

### HU-010: Cambiar cálculo de multa a Tarifa Fija (Strategy)

**Como** bibliotecario
**Quiero** cambiar la política de multas a una tarifa fija, sin importar los días de retraso
**Para** adaptarme a una nueva promoción o política de la biblioteca

#### Criterios de Aceptación

1.  ✅ Debe existir una estrategia `CalculoMultaTarifaFija` que implemente `CalculoMultaStrategy`.
2.  ✅ El cálculo debe retornar `TARIFA_FIJA` si `fecha_devolucion > fecha_vencimiento`, sino 0.
3.  ✅ El cambio de estrategia en `BibliotecaService` debe ser dinámico.

#### Ejemplo de Implementación

```python
from python_biblioteca.patrones.strategy.impl.calculo_multa_tarifa_fija import CalculoMultaTarifaFija

# Cambiar la estrategia dinámicamente
TARIFA_FIJA_TOTAL = 300.0
estrategia_fija = CalculoMultaTarifaFija(TARIFA_FIJA_TOTAL)
biblioteca_service.set_calculo_multa_strategy(estrategia_fija)

# Crear otro préstamo y simular devolución tardía (5 días)
# ... (crear prestamo_3) ...
fecha_devolucion_simulada_2 = datetime.now() + timedelta(days=5)

multa_calculada_2 = biblioteca_service.procesar_devolucion_y_calcular_multa(
    prestamo_id=prestamo_3.id,
    fecha_devolucion=fecha_devolucion_simulada_2
)

print(f"\nEstrategia: Tarifa Fija ({TARIFA_FIJA_TOTAL})")
print(f"Multa calculada por 5 días de retraso: ${multa_calculada_2}")

# Output:
# Estrategia: Tarifa Fija (300.0)
# Multa calculada por 5 días de retraso: $300.0
```

#### Métricas de Éxito

  - Flexibilidad: 100% (el servicio no cambia, solo la estrategia).
  - Precisión del cálculo: 100%.

-----

## Módulo: Persistencia de Datos

### HU-011: Persistir estado de la biblioteca en Disco

**Como** bibliotecario
**Quiero** guardar el estado completo del sistema (socios, recursos, préstamos) en un archivo
**Para** poder recuperar los datos en una sesión futura y evitar pérdidas

#### Criterios de Aceptación

1.  ✅ Se debe serializar el objeto principal (ej. `BibliotecaService` o un DTO) usando `pickle`.
2.  ✅ El archivo se guarda en un directorio específico (ej. `data/biblioteca.dat`).
3.  ✅ El sistema debe manejar `IOException` (o `OSError`) y envolverla en `PersistenciaException`.
4.  ✅ Se debe imprimir un mensaje de éxito.

#### Precondiciones

  - El sistema tiene datos en memoria (socios, recursos, etc.).

#### Postcondiciones

  - Se crea un archivo binario `biblioteca.dat` en el disco.

#### Ejemplo de Implementación

```python
from python_biblioteca.excepciones.persistencia_exception import PersistenciaException
import pickle
import os

def persistir_biblioteca(servicio, ruta="data/biblioteca.dat"):
    try:
        os.makedirs(os.path.dirname(ruta), exist_ok=True)
        with open(ruta, "wb") as f:
            pickle.dump(servicio, f)
        print(f"Datos de biblioteca guardados exitosamente en {ruta}")
    except (OSError, pickle.PicklingError) as e:
        raise PersistenciaException(f"Error al guardar datos: {e}")

try:
    persistir_biblioteca(biblioteca_service)
except PersistenciaException as e:
    print(e)

# Output:
# Datos de biblioteca guardados exitosamente en data/biblioteca.dat
```

-----

### HU-012: Leer estado de la biblioteca desde Disco

**Como** bibliotecario
**Quiero** cargar el estado completo del sistema desde un archivo al iniciar
**Para** continuar la operación desde donde la dejé

#### Criterios de Aceptación

1.  ✅ Se debe deserializar el objeto desde `data/biblioteca.dat` usando `pickle`.
2.  ✅ Si el archivo no existe, se debe lanzar `PersistenciaException` (o iniciar un estado vacío).
3.  ✅ Si hay error de `pickle` (ej. `UnpicklingError`), lanzar `PersistenciaException`.
4.  ✅ El objeto cargado debe reemplazar el estado actual en memoria.

#### Ejemplo de Implementación

```python
def cargar_biblioteca(ruta="data/biblioteca.dat"):
    if not os.path.exists(ruta):
        raise PersistenciaException(f"Archivo no encontrado: {ruta}")
    try:
        with open(ruta, "rb") as f:
            servicio = pickle.load(f)
        print(f"Datos de biblioteca cargados exitosamente desde {ruta}")
        return servicio
    except (OSError, pickle.UnpicklingError) as e:
        raise PersistenciaException(f"Error al cargar datos: {e}")

try:
    biblioteca_cargada = cargar_biblioteca()
    print(f"Sistema cargado. Socios: {len(biblioteca_cargada.socios)}")
except PersistenciaException as e:
    print(e)

# Output:
# Datos de biblioteca cargados exitosamente desde data/biblioteca.dat
# Sistema cargado. Socios: 1
```

-----

## Casos de Uso Extendidos

### CU-001: Flujo Completo de Préstamo, Devolución y Multa

**Actores**: Bibliotecario, Socio
**Objetivo**: Simular el ciclo de vida completo de un préstamo con retraso.
**Flujo Principal**:

1.  **Registro** (Bibliotecario):
      - Configura `BibliotecaService` con `CalculoMultaPorDia` (Strategy).
      - Registra `Socio` "Ana Torres" (HU-004).
      - Registra `Libro` "Cien Años de Soledad" con `RecursoFactory` (HU-001).
2.  **Préstamo** (Bibliotecario):
      - Presta el libro a Ana Torres (HU-005). El libro queda `PRESTADO`.
      - La fecha de vencimiento se fija para `hoy + 15 días`.
3.  **Paso del Tiempo** (Sistema):
      - Pasan 20 días.
      - `ControlVencimientosTask` (HU-008) detecta el préstamo como `VENCIDO` en el día 16.
4.  **Devolución y Multa** (Bibliotecario):
      - Ana Torres devuelve el libro (20 días después).
      - `BibliotecaService.procesar_devolucion...` (HU-009) detecta 5 días de retraso.
      - El sistema (usando la Strategy) calcula la multa (ej. 5 días \* $50/día = $250).
      - El estado del libro vuelve a `DISPONIBLE` (HU-006).

-----

### CU-002: Intento de Préstamo de Recurso No Disponible

**Actores**: Bibliotecario, Socio A, Socio B
**Objetivo**: Asegurar que el sistema previene préstamos duplicados.
**Flujo Principal**:

1.  **Préstamo A** (Bibliotecario):
      - Registra `Libro` "Don Quijote".
      - Registra `Socio A` "Carlos Ruiz".
      - Presta "Don Quijote" a "Carlos Ruiz" (HU-005). Estado: `PRESTADO`.
2.  **Préstamo B** (Bibliotecario):
      - Registra `Socio B` "Laura Paez".
      - Laura Paez solicita "Don Quijote" (que ya está prestado).
3.  **Excepción** (Sistema):
      - Bibliotecario intenta `BibliotecaService.realizar_prestamo(laura, don_quijote)`.
      - El sistema valida `libro.estado` y lanza `RecursoNoDisponibleException`.
      - Bibliotecario informa a Laura que el libro no está disponible.

-----

## Flujos Alternativos y Excepciones

### FE-001: Manejo de Excepción RecursoNoDisponibleException

**Escenario**: Un socio intenta tomar prestado un libro que ya está prestado o reservado.
**Flujo de Excepción (en `main.py` o UI)**:

```python
try:
    biblioteca_service.realizar_prestamo(dni_socio, id_recurso)
except RecursoNoDisponibleException as e:
    print("--- OPERACIÓN CANCELADA ---")
    print(f"Error: {e}")
    print(f"El recurso '{e.recurso.titulo}' no está disponible.")
    print("Sugerencia: Intente reservar o consulte la fecha de devolución.")
```

-----

### FE-002: Manejo de Excepción SocioNoEncontradoException

**Escenario**: Un bibliotecario intenta registrar un préstamo para un DNI que no existe.
**Flujo de Excepción**:

```python
try:
    biblioteca_service.realizar_prestamo(dni_inexistente, id_recurso)
except SocioNoEncontradoException as e:
    print("--- OPERACIÓN CANCELADA ---")
    print(f"Error: {e}")
    print(f"No se encontró un socio con el DNI: {e.dni}")
    print("Sugerencia: Registre al socio antes de realizar un préstamo.")
```

-----

### FE-003: Manejo de Excepción PersistenciaException (Al inicio)

**Escenario**: El programa inicia, pero el archivo `data/biblioteca.dat` está corrupto o no se encuentra.
**Flujo de Excepción**:

```python
try:
    biblioteca_service = cargar_biblioteca("data/biblioteca.dat")
    print("Sistema cargado exitosamente.")
except PersistenciaException as e:
    print(f"ADVERTENCIA: No se pudo cargar el estado previo: {e}")
    print("Iniciando un sistema nuevo (base de datos vacía).")
    # Inicializar un BibliotecaService vacío
    biblioteca_service = BibliotecaService() 
```

-----

## Criterios de Aceptación

### Criterios Funcionales

| ID | Criterio | Verificación |
| :--- | :--- | :--- |
| CF-001 | Sistema crea recursos usando Factory | ✅ Test: `factory.crear_recurso("libro")` retorna `Libro` |
| CF-002 | Sistema previene préstamos duplicados | ✅ Test: Prestar mismo libro 2 veces → `RecursoNoDisponibleException` |
| CF-003 | Sistema notifica a observadores | ✅ Test: Prestar → `Observer.update()` es llamado |
| CF-004 | Sistema cambia cálculo de multa (Strategy) | ✅ Test: Cambiar Strategy → `calcular_multa()` retorna valor diferente |
| CF-005 | Sistema detecta vencimientos | ✅ Test: `ControlVencimientosTask` identifica préstamo vencido |
| CF-006 | Sistema persiste y recupera estado | ✅ Test: Persistir + Cargar → Datos idénticos |

### Criterios No Funcionales

| ID | Criterio | Verificación |
| :--- | :--- | :--- |
| CNF-001 | **Performance**: Búsqueda de socio por DNI \< 0.5 seg (con 1000 socios) | ✅ Test: Medir tiempo de `buscar_socio` |
| CNF-002 | **Concurrencia**: Tarea de Vencimientos no bloquea préstamos | ✅ Test: Realizar préstamo mientras `ControlVencimientosTask` corre |
| CNF-003 | **Integridad**: Datos serializados (pickle) recuperables 100% | ✅ Test: Persistir + Cargar + Comparar hash |
| CNF-004 | **Manejo de errores**: Excepciones customizadas se lanzan (no `Exception` genérica) | ✅ Review: Verificar `try...except` con excepciones específicas |
| CNF-005 | **Acoplamiento**: `BibliotecaService` no sabe la lógica de multas (Strategy) | ✅ Review: `BibliotecaService` solo llama a `strategy.calcular()` |
| CNF-006 | **Acoplamiento**: `BibliotecaService` no sabe quién observa (Observer) | ✅ Review: `BibliotecaService` solo llama a `notify_observers()` |

-----