class Pila:
    class Nodo:
        #Nodo interno para la pila
        def __init__(self, dato):
            self.dato = str(dato)  #Aseguramos que sea String
            self.siguiente = None
    
    def __init__(self):
        #Inicializa una pila vacía
        self.cima = None
        self.contador = 0

    def apilar(self, elemento): 
        #Inserta un elemento en la pila (push)
        elemento = str(elemento)
        nuevo_nodo = self.Nodo(elemento)
        
        nuevo_nodo.siguiente = self.cima
        self.cima = nuevo_nodo
        self.contador += 1
        return True

    def desapilar(self):  
        #Saca un elemento de la pila (pop)
        if self.esta_vacia():
            print("No hay elementos para sacar.")
            return None
        
        dato_sacado = self.cima.dato
        self.cima = self.cima.siguiente
        self.contador -= 1
        return dato_sacado

    def siguiente(self):  
        #Muestra el siguiente elemento que se sacaría sin sacarlo
        if self.esta_vacia():
            return None
        else:
            return self.cima.dato

    def contar(self):
        #Retorna el número de elementos en la pila
        return self.contador

    def mostrar(self):
        #Muestra el contenido de la pila
        if self.esta_vacia():
            return "Pila vacía"
        
        elementos = []
        actual = self.cima
        while actual:
            elementos.append(actual.dato)
            actual = actual.siguiente
        
        return " → ".join(elementos)

    def esta_vacia(self):
        #Comprueba si la pila está vacía
        return self.cima is None

    def __str__(self):
        return self.mostrar()

class Cola:
    class Nodo:
        #Nodo interno para la cola
        def __init__(self, dato):
            self.dato = dato  #Puede ser cualquier tipo Object
            self.siguiente = None
    
    def __init__(self):
        #Inicializa una cola vacía
        self.frente = None
        self.final = None
        self.contador = 0
    
    def mostrar(self):
        #Muestra el contenido de la cola
        if self.esta_vacia():
            return "Cola vacía"
        
        elementos = []
        actual = self.frente
        while actual:
            elementos.append(str(actual.dato))
            actual = actual.siguiente
        
        return " - ".join(elementos)
    
    def insertar(self, elemento):
        #Inserta un elemento en la cola (enqueue)
        nuevo_nodo = self.Nodo(elemento)
        
        if self.esta_vacia():
            self.frente = nuevo_nodo
            self.final = nuevo_nodo
        else:
            self.final.siguiente = nuevo_nodo
            self.final = nuevo_nodo
        
        self.contador += 1
    
    def sacar(self):
        #Saca un elemento de la cola (dequeue)
        if self.esta_vacia():
            print("Error: Cola vacía")
            return None
        
        dato_sacado = self.frente.dato
        self.frente = self.frente.siguiente
        
        #Si la cola queda vacía, actualiza final
        if self.frente is None:
            self.final = None
        self.contador -= 1
        return dato_sacado
    
    def siguiente(self):
        #Muestra el siguiente elemento que se sacaría sin sacarlo
        if self.esta_vacia():
            print("Error: Cola vacía")
            return None
        return self.frente.dato
    
    def esta_vacia(self):
        #Comprueba si la cola está vacía
        return self.frente is None
    
    def __str__(self):
        return self.mostrar()
    
class Principal:
    @staticmethod
    def ejemplo_pila_historial_navegacion():
        """Historial de navegación web"""
        print("-" * 60)
        print("Ejemplo 1: Historial de navegación web (Pila)")
        print("-" * 60)
        
        historial = Pila()

        paginas = ["google.com", "facebook.com", "github.com", "stackoverflow.com"]
        
        print("Navegando por páginas web:")
        for pagina in paginas:
            historial.apilar(pagina)
            print(f"Visitada: {pagina}")
        
        print(f"\nHistorial actual ({historial.contar()} páginas):")
        print(historial.mostrar())
        
        print(f"\nSiguiente página al retroceder: {historial.siguiente()}")

    @staticmethod
    def ejemplo_cola_banco():
        """Simulación de cola en banco"""
        print("\n" + "-" * 60)
        print("Ejemplo 2: Simulación de cola en banco (Cola)")
        print("-" * 60)
        
        class Cliente:
            def __init__(self, nombre, tipo_operacion):
                self.nombre = nombre
                self.tipo_operacion = tipo_operacion
            
            def __str__(self):
                return f"{self.nombre} ({self.tipo_operacion})"
        
        cola_banco = Cola()

        clientes = [
            Cliente("Ana García", "Depósito"),
            Cliente("Brizia Cabral", "Retiro"),
            Cliente("María Torres", "Consulta"),
            Cliente("Caleb Pérez", "Transferencia")
        ]
        
        print("Clientes llegando al banco:")
        for cliente in clientes:
            cola_banco.insertar(cliente)
            print(f"Llega: {cliente}")
        
        print("\nAtendiendo clientes:")
        turno = 1
        while not cola_banco.esta_vacia():
            cliente_actual = cola_banco.sacar()
            print(f"Turno {turno}: Atendiendo a {cliente_actual}")
            turno += 1
            
            #Simulación de atención
            if not cola_banco.esta_vacia():
                print(f"   Próximo cliente: {cola_banco.siguiente()}")
            print()  

    @staticmethod
    def ejecutar_todos_los_ejemplos():
        Principal.ejemplo_pila_historial_navegacion()
        Principal.ejemplo_cola_banco()

#Ejecutar la demostración
if __name__ == "__main__":
    Principal.ejecutar_todos_los_ejemplos()