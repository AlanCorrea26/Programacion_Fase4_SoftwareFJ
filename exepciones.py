class SoftwareFJError(Exception):
    """Clase base para todas las excepciones del sistema Software FJ."""
    pass

class DatosInvalidosError(SoftwareFJError):
    """Lanzada cuando la entrada de datos no cumple con las validaciones."""
    pass

class ServicioNoDisponibleError(SoftwareFJError):
    """Lanzada cuando un servicio solicitado no puede procesarse."""
    pass