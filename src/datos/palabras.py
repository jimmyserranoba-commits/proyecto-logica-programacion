import random

# Banco de palabras predefinidas
BANCO_PALABRAS = [
    "PYTHON",
    "LOGICA",
    "ALGORITMO",
    "PROGRAMACION",
    "VARIABLE",
    "SISTEMA",
    "CODIGO",
    "AHORCADO"
]

def obtener_palabra_aleatoria():
    """Selecciona y retorna una palabra al azar del banco de datos."""
    return random.choice(BANCO_PALABRAS)