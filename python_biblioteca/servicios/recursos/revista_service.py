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