from abc import ABC, abstractmethod
from exepciones import DatosInvalidosError

class EntidadBase(ABC):
    @abstractmethod
    def obtener_resumen(self):
        pass

class Cliente(EntidadBase):
    def __init__(self, id_cliente, nombre, correo):
        # Validación estricta y encapsulamiento
        if not id_cliente or not nombre:
            raise DatosInvalidosError("ID y nombre son obligatorios.")
        self.__id_cliente = id_cliente 
        self.__nombre = nombre
        self.__correo = correo

    def obtener_resumen(self):
        return f"Cliente: {self.__nombre} | ID: {self.__id_cliente}"

    @property
    def nombre(self):
        return self.__nombre

class Servicio(ABC):
    def __init__(self, nombre_servicio, precio_base):
        self.nombre_servicio = nombre_servicio
        self.precio_base = precio_base

    @abstractmethod
    def calcular_costo(self, cantidad):
        pass

class ReservaSala(Servicio):
    def calcular_costo(self, horas):
        return self.precio_base * horas

class AlquilerEquipo(Servicio):
    def calcular_costo(self, dias):
        return (self.precio_base * dias) * 1.15 # 15% adicional

class AsesoriaEspecializada(Servicio):
    def calcular_costo(self, sesiones):
        return self.precio_base * sesiones