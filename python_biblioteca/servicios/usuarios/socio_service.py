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