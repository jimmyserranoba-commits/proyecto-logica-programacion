from datos.palabras import obtener_palabra_aleatoria

def iniciar_partida():
    """Funcionalidad 1: Inicializa el estado de una nueva partida con 6 vidas."""
    palabra = obtener_palabra_aleatoria()
    return {
        "palabra_secreta": palabra,
        "letras_acertadas": [],
        "letras_falladas": [],
        "vidas": 6
    }

def procesar_letra(estado, letra):
    """Funcionalidad 2: Valida si la letra es repetida y comprueba si pertenece a la palabra."""
    letra = letra.upper()

    if letra in estado["letras_acertadas"] or letra in estado["letras_falladas"]:
        return "repetida"

    if letra in estado["palabra_secreta"]:
        estado["letras_acertadas"].append(letra)
        return "acierto"
    else:
        estado["letras_falladas"].append(letra)
        estado["vidas"] -= 1
        return "fallo"

def obtener_palabra_oculta(estado):
    """Genera la palabra con guiones bajos y las letras acertadas."""
    return " ".join(
        letra if letra in estado["letras_acertadas"] else "_"
        for letra in estado["palabra_secreta"]
    )

def verificar_victoria(estado):
    """Retorna True si todas las letras de la palabra fueron adivinadas."""
    return all(letra in estado["letras_acertadas"] for letra in estado["palabra_secreta"])