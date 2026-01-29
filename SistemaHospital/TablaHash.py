import hashlib
import math

def hash_160_bits(data: str) -> bytes:
    if not isinstance(data, str):
        raise TypeError("El dato debe ser una cadena de texto.")
    sha256_hash = hashlib.sha256(data.encode('utf-8')).digest()

    #Limitar a 160 bits
    return sha256_hash[:math.ceil(160 / 8)]

# Hecho por Brizia y Edson