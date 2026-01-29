from ListaPacientes import ListaPacientes
from Interfaz import SistemaHospital
from Paciente import Paciente

import time
import tracemalloc
import pandas as pd
import matplotlib.pyplot as plt
import random

class Metricas:
    def __init__(self):
        self.asignaciones = 0
        self.comparaciones = 0

def funcion_medir(func, *args):
    m = Metricas()
    tracemalloc.start()
    inicio = time.perf_counter()

    func(*args, m)

    fin = time.perf_counter()
    current, peak = tracemalloc.get_traced_memory()
    tracemalloc.stop()

    return {
        "Tiempo(s)": fin - inicio,
        "Memoria(KB)": peak / 1024,
        "Asignaciones": m.asignaciones,
        "Comparaciones": m.comparaciones
    }

#Funciones
def mostrar_pacientes_medido(lista, m):
    actual = lista.cabeza
    m.asignaciones += 1

    while actual:
        m.comparaciones += 1
        actual = actual.siguiente
        m.asignaciones += 1

def buscar_paciente_medido(lista, id_buscar, m):
    actual = lista.cabeza
    posicion = 0
    m.asignaciones += 1

    while actual:
        m.comparaciones += 1
        if actual.paciente.id == id_buscar:
            return posicion
        actual = actual.siguiente
        posicion += 1
        m.asignaciones += 2

    return -1
    
sistema = SistemaHospital()

sizes = [100, 500, 1000, 2000]
resultado = {}
print(resultado)

for size in sizes:
    sistema = SistemaHospital()

    #Llenar lista
    for i in range(size):
        p = Paciente(i, f"Paciente{i}", random.randint(1,3), "10:00")
        sistema.lista_pacientes.agregar(p)

    #Medir búsqueda
    resultado[f"buscar_{size}"] = funcion_medir(
        buscar_paciente_medido,
        sistema.lista_pacientes,
        size - 1
    )

    #Medir mostrar
    resultado[f"mostrar_{size}"] = funcion_medir(
        mostrar_pacientes_medido,
        sistema.lista_pacientes
    )

#DataFrame
df = pd.DataFrame(resultado)
print(df)

#Gráficas
for metric in df.index:
    plt.figure(figsize=(8,5))
    df.loc[metric].plot(kind='bar', color='skyblue')
    plt.title(f'{metric} en funciones del Sistema Hospital')
    plt.ylabel(metric)
    plt.xticks(rotation=45)
    plt.tight_layout()
    plt.show()