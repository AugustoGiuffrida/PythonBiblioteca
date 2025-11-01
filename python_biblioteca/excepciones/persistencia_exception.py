from python_biblioteca.excepciones.biblioteca_exception import BibliotecaException
from python_biblioteca.excepciones.mensajes_exception import (
    MSG_USER_PERSISTENCIA_LECTURA,
    MSG_USER_PERSISTENCIA_ESCRITURA,
    MSG_TECH_PERSISTENCIA_ERROR
)

class PersistenciaException(BibliotecaException):
    """
    Lanzada cuando ocurre un error durante la serialización (pickle)
    o la lectura/escritura de un archivo. (HU-011, HU-012)
    """
    
    def __init__(self, es_lectura: bool = False, causa_original: Exception = None):
        
        mensaje_usuario = (MSG_USER_PERSISTENCIA_LECTURA 
                           if es_lectura 
                           else MSG_USER_PERSISTENCIA_ESCRITURA)
        
        mensaje_tecnico = str(causa_original) or MSG_TECH_PERSISTENCIA_ERROR
        
        super().__init__(mensaje_usuario, mensaje_tecnico)
        self._causa_original = causa_original

    def get_causa_original(self) -> Exception:
        return self._causa_original