#Autor:Angel vasquez sequeda
from collections import deque
class Paciente:
    def __init__(self,nombre, motivo):
        self.nombre = nombre
        self.motivo = motivo

    def __str__(self):
        return f"{self.nombre} - {self.motivo}"
    
class ColaTurnos:
    def __init__(self):
        self.cola = deque()

    def agregar_paciente(self, paciente):
        self.cola.append(paciente)
        print("Paciente agregado correctamente")

    def atender_paciente(self,):
        if len(self.cola) == 0:
            print("No hay pacientes en espera")
        else:
            paciente = self.cola.popleft()
            print("Paciente atendido: ", paciente)

    def ver_siguiente(self):
        if len(self.cola) == 0:
            print("No hay pacientes en espera")
        else:
            print("Siguiente paciente: " , self.cola[0])

    def mostrar_cola(self):
        if len(self.cola) == 0:
            print("La cola esta vacia")
        else:
            print("Pacientes en espera: ")
            for paciente in self.cola:
                print(paciente)

sistema = ColaTurnos()

while True:
    print("\n-----sistema de turnos-----")
    print("1.Agregar paciente")
    print("2.Atender paciente")
    print("3.Ver paciente siguiente")
    print("4.Mostrar cola")
    print("5. Salir")

    opcion = input("Por favor ingrese una opcion ")

    if opcion == "1":
        nombre = input("Nombre del paciente: ")
        motivo = input("Motivo de consulta: ")
        P = Paciente(nombre,motivo)
        sistema.agregar_paciente(P)

    elif opcion == "2":
        sistema.atender_paciente()

    elif opcion == "3":
        sistema.ver_siguiente()
    
    elif opcion == "4":
        sistema.mostrar_cola()
    
    elif opcion == "5":
        print("Programa finalizado ")
        break
    
    else:
        print("Opcion invalida")

