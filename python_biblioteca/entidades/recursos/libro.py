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