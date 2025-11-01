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