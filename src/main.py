from logica.motor_juego import (
    iniciar_partida,
    procesar_letra,
    obtener_palabra_oculta,
    verificar_victoria
)
from presentacion.consola import (
    mostrar_estado,
    pedir_letra,
    preguntar_reiniciar
)

def ejecutar_juego():
    print("=== BIENVENIDO AL JUEGO DEL AHORCADO ===")

    while True:
        estado = iniciar_partida()

        while estado["vidas"] > 0 and not verificar_victoria(estado):
            palabra_oculta = obtener_palabra_oculta(estado)
            mostrar_estado(palabra_oculta, estado["vidas"], estado["letras_falladas"])

            letra = pedir_letra()
            resultado = procesar_letra(estado, letra)

            if resultado == "repetida":
                print("🔁 Ya ingresaste esa letra. Intenta con otra.")
            elif resultado == "acierto":
                print("✅ ¡Bien! La letra está en la palabra.")
            else:
                print("❌ Incorrecto. Pierdes una vida.")

        # Resultado final de la partida
        mostrar_estado(obtener_palabra_oculta(estado), estado["vidas"], estado["letras_falladas"])
        if verificar_victoria(estado):
            print(f"\n🎉 ¡GANASTE! La palabra era: {estado['palabra_secreta']}")
        else:
            print(f"\n💀 PERDISTE. La palabra era: {estado['palabra_secreta']}")

        if not preguntar_reiniciar():
            print("¡Gracias por jugar! Hasta pronto.")
            break

if __name__ == "__main__":
    ejecutar_juego()