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