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