class Cola:
    def __init__(self, capacidad):
        self.capacidad = capacidad
        self.cola = []

    def esta_vacia(self):
        return len(self.cola) == 0

    def esta_llena(self):
        return len(self.cola) == self.capacidad

    def insertar(self, id_paciente):
        if self.esta_llena():
            print("La cola está llena")
            return
        self.cola.append(id_paciente)

    def mostrar(self):
        if self.esta_vacia():
            print("Cola vacía")
            return
        print("Sala de espera:", self.cola)

# Hecho por Brizia y Edson