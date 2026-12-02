def mostrar_estado(palabra_oculta, vidas, letras_falladas):
    """Funcionalidad 3: Muestra en pantalla los guiones, fallos y vidas restantes."""
    print("\n" + "=" * 35)
    print(f"Palabra:  {palabra_oculta}")
    print(f"Vidas:    {vidas} / 6")
    print(f"Fallos:   {', '.join(letras_falladas) if letras_falladas else 'Ninguno'}")
    print("=" * 35)

def pedir_letra():
    """Captura una sola letra válida desde el teclado."""
    while True:
        letra = input("Ingresa una letra: ").strip()
        if len(letra) == 1 and letra.isalpha():
            return letra
        print("⚠️ Por favor, ingresa solo UNA letra válida.")

def preguntar_reiniciar():
    """Funcionalidad 4: Permite iniciar una nueva partida o salir del programa."""
    opcion = input("\n¿Deseas jugar otra partida? (S/N): ").strip().upper()
    return opcion == "S"