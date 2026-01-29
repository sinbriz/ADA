import time
from ListaPacientes import ListaPacientes
from Cola import Cola
from Paciente import Paciente
#A lo largo del sistema mandamos a llamar nuestras funciones como (agregar, buscar_por_id, etc) 

class SistemaHospital:
    def __init__(self):
        #Inicializa atributos
        self.lista_pacientes = ListaPacientes()
        self.cola = Cola(capacidad=160)

    def mostrar_pacientes(self):
        #Imprime pacientes
        print("\nLista de Pacientes:")
        self.lista_pacientes.mostrar()

    def agregar_paciente(self):
        #Agregar paciente, id, estado y hora
        while True:
            id_input = input("ID del paciente (solo números): ")
            #Verificamos si es un entero y si es único
            if id_input.isdigit():
                id = int(id_input)
                if self.lista_pacientes.existe_id(id):
                    print("Ese ID ya existe, intenta otro.")
                else:
                  break
            else:
                print("El ID debe ser un número entero.")
        nombre = input("Nombre del paciente: ")
        estado = int(input("Estado (1=Crítico, 2=Urgente, 3=Estable): "))
        hora = input("Hora de llegada (HH:MM): ")

        paciente_nuevo = Paciente(id, nombre, estado, hora)
        self.lista_pacientes.agregar(paciente_nuevo)

        print("Paciente agregado/a correctamente.")

    def buscar_paciente(self):
        #Buscamos paciente con ID
        id_input = input("Ingresa el ID del paciente a buscar: ")
        #Verificamos q sea entero
        if not id_input.isdigit():
            print("El ID debe ser un número.")
            return

        id = int(id_input)

        resultado = self.lista_pacientes.buscar_por_id(id)

        if resultado:
            print("\nPaciente encontrado/a:")
            print(resultado)
        else:
            print("Paciente no encontrado/a.")

    def ordenar_pacientes(self):
        #Ordenamos por prioridad, si es crítico lo acomodamos para mostrarlo primedo, 
        # urgentes van después y al último los estables 
        self.lista_pacientes.ordenar_por_prioridad()

        print("Pacientes ordenados por prioridad.")
        print("\nLista de Pacientes:")
        self.lista_pacientes.mostrar()
        
    def enviar_a_cola(self):
        #Mandar pacientes a fila de espera
        id_input = input("ID del paciente a enviar a sala de espera: ")
        #Entero
        if not id_input.isdigit():
            print("El ID debe ser un número.")
            return
        
        id = int(id_input)
        #Respuesta
        if not self.lista_pacientes.existe_id(id):
            print("Paciente no encontrado")
            return

        self.cola.insertar(id)

        print(f"Paciente con ID {id} agregado a sala de espera")
        self.cola.mostrar()

    def menu_principal(self):
        #Muestra en terminal
        while True:
            print("\n Sistema Hospital ")
            print("1. Mostrar pacientes")
            print("2. Agregar paciente")
            print("3. Buscar paciente por ID")
            print("4. Ordenar por prioridad")
            print("5. Enviar paciente a espera")
            print("6. Salir")

            opcion = input("Elige una opción: ")

            if opcion == "1":
                self.mostrar_pacientes()
            elif opcion == "2":
                self.agregar_paciente()
            elif opcion == "3":
                self.buscar_paciente()
            elif opcion == "4":
                self.ordenar_pacientes()
            elif opcion == "5":
                self.enviar_a_cola()
            elif opcion == "6":
                print("Saliendo del sistema...")
                break
            else:
                print("Opción inválida")

if __name__ == "__main__":
    sistema = SistemaHospital()
    sistema.menu_principal()

# Hecho por Brizia y Edson