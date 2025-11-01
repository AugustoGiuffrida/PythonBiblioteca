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