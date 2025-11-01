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