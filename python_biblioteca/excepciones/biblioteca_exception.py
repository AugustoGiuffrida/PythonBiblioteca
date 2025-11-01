class BibliotecaException(Exception):
    """
    Excepción base para todos los errores de dominio
    en el sistema de gestión de biblioteca.
    """

    def __init__(self, mensaje_usuario: str, mensaje_tecnico: str = ""):
        super().__init__(mensaje_usuario)
        self._mensaje_usuario = mensaje_usuario
        self._mensaje_tecnico = mensaje_tecnico

    def get_user_message(self) -> str:
        """Obtiene el mensaje orientado al usuario."""
        return self._mensaje_usuario
    
    def get_technical_message(self) -> str:
        """Obtiene el mensaje técnico para logs."""
        return self._mensaje_tecnico or self._mensaje_usuario