from TablaHash import hash_160_bits

class ListaPacientes:

    class NodoPaciente:
      #Creación de nodo entre pacientes
        def __init__(self, id, paciente, hora, estado):
            self.id = id
            self.paciente = paciente
            self.hora = hora
            self.estado = estado
            self.siguiente = None
            self.anterior = None
            self.hash = None

    def __init__(self):
        self.cabeza = None

    def agregar(self, paciente):
      #Agrega paciente, id, hora y estado (al final de la lista enlazada) 
        nuevo = self.NodoPaciente(paciente.id, paciente, paciente.hora_llegada, paciente.estado)
      #Inicia cadena para asignar su respectivo hash 
        cadena = f"{paciente.id}-{paciente.nombre}-{paciente.hora_llegada}-{paciente.estado}"
        nuevo.hash = hash_160_bits(cadena)

        if not self.cabeza:
            self.cabeza = nuevo
            return

        actual = self.cabeza
        while actual.siguiente:
            actual = actual.siguiente
        #Insertar al final
        actual.siguiente = nuevo
        nuevo.anterior = actual
    
    def existe_id(self, id):
      #Verficar que cada id es único
        actual = self.cabeza
        while actual:
            if actual.paciente.id == id:
              return True
            actual = actual.siguiente
        return False

    def mostrar(self):
      #Imprime los datos del paciente
        actual = self.cabeza
        if not actual:
          #Si no hay datos, imprime "Lista vacía"
            print("Lista vacía")
            return

        while actual:
            p = actual.paciente
            print(f"{p.nombre} (ID:{p.id}, Estado:{p.estado}), Hora:{actual.hora}, Hash:{actual.hash.hex()[:10]}")
            actual = actual.siguiente

    def ordenar_por_prioridad(self):
    # Ordena la lista por prioridad médica usando Bubble Sort.
    # Entre mayor es el número menor la prioridad (1=Critico, 2=Urgente, 3=Estable)
        if not self.cabeza or not self.cabeza.siguiente:
            return
      #Revisa si ya hubo intercambio entre los valores
        cambiado = True
        while cambiado:
            cambiado = False
            actual = self.cabeza

            while actual.siguiente:
                p1 = actual.paciente
                p2 = actual.siguiente.paciente
        #Si no hubo intercambio y es necesario, lo hace al verficar que los estados con mayor valor(3 o 2) estén antes del 1
                if p1.estado > p2.estado:
                    actual.paciente, actual.siguiente.paciente = p2, p1
                    cambiado = True

                actual = actual.siguiente

    def buscar_por_id(self, id):
      #Reconoce el id ingresado e imprime los datos respectivos
        actual = self.cabeza
        posicion = 0

        while actual:
            if actual.paciente.id == id:
                return {'posicion': posicion, 'id': actual.paciente.id, 'nombre': actual.paciente.nombre,
                        'estado': actual.paciente.estado, 'hora': actual.hora}

            actual = actual.siguiente
            posicion += 1

        return None

# Hecho por Brizia y Edson