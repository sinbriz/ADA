class Paciente:
    def __init__(self, id, nombre, estado, hora):
        self.id = id
        self.nombre = nombre
        self.estado = estado  #1=Crítico, 2=Urgente, 3=Estable
        self.hora_llegada = hora

    def __str__(self):
        return f"{self.nombre} (ID:{self.id}, Estado:{self.estado})"

# Hecho por Brizia y Edson