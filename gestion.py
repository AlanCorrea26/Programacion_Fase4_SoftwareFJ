import logging
from exepciones import DatosInvalidosError

# Configuración del log
logging.basicConfig(
    filename='eventos.log', 
    level=logging.ERROR,
    format='%(asctime)s - %(levelname)s - %(message)s'
)

class Reserva:
    def __init__(self, cliente, servicio, cantidad):
        self.cliente = cliente
        self.servicio = servicio
        self.cantidad = cantidad

    def procesar(self):
        try:
            if not isinstance(self.cantidad, (int, float)) or self.cantidad <= 0:
                raise DatosInvalidosError("La cantidad debe ser un número positivo.")
            
            total = self.servicio.calcular_costo(self.cantidad)
            print(f"ÉXITO: {self.servicio.nombre_servicio} para {self.cliente.nombre}. Total: ${total}")
            
        except DatosInvalidosError as e:
            logging.error(f"Error de validación: {e} | Cliente: {self.cliente.nombre}")
            print(f"ERROR: {e}")
        except Exception as e:
            logging.error(f"Error inesperado: {e}")
            print("Sistema estable: Error crítico manejado.")
        finally:
            print("--- Fin de operación ---")