from modelos import Cliente, ReservaSala, AlquilerEquipo, AsesoriaEspecializada
from gestion import Reserva

def ejecutar_simulacion():
    sala = ReservaSala("Sala A", 100)
    pc = AlquilerEquipo("Laptop", 50)
    pro = AsesoriaEspecializada("Consultoría", 200)

    # 10 casos: 5 correctos y 5 con errores (como pide la guía)
    pruebas = [
        ("101", "Andrés", sala, 3),    
        ("102", "Marta", pc, 2),       
        ("103", "Luis", pro, -5),      # Error: cantidad negativa
        ("", "Fallo", sala, 5),        # Error: ID vacío
        ("104", "Sofía", pc, 1),       
        ("105", "Pedro", pro, 4),      
        ("106", "Lucía", sala, 0),     # Error: cantidad cero
        ("107", "Juan", pc, 10),       
        ("108", "Elena", pro, 2),      
        ("109", "Mateo", sala, "abc")  # Error: no es número
    ]

    for id_c, nom, serv, cant in pruebas:
        try:
            cli = Cliente(id_c, nom, "test@mail.com")
            res = Reserva(cli, serv, cant)
            res.procesar()
        except Exception as e:
            print(f"Error creando cliente/reserva: {e}")

if __name__ == "__main__":
    ejecutar_simulacion()