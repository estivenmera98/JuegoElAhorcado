from random import choice

from juego import Partida
from palabras import PALABRAS


MENSAJES = {
    "invalida": "Ingresa una sola letra de la A a la Z o la Ñ.",
    "repetida": "Ya probaste esa letra.",
    "acierto": "¡Acertaste!",
    "fallo": "Esa letra no está en la palabra.",
}


def mostrar_estado(partida):
    usadas = ", ".join(sorted(partida.letras_usadas)) or "ninguna"
    print(f"Palabra: {partida.tablero}")
    print(f"Vidas: {partida.vidas} | Letras usadas: {usadas}")


def main():
    partida = Partida(choice(PALABRAS))
    print("Juego del Ahorcado")

    while not partida.terminada:
        print()
        mostrar_estado(partida)
        try:
            entrada = input("Ingresa una letra: ")
        except (EOFError, KeyboardInterrupt):
            print("\nPartida interrumpida.")
            return
        resultado = partida.intentar(entrada)
        print(MENSAJES[resultado])

    print()
    mostrar_estado(partida)
    if partida.ganada:
        print("¡Ganaste!")
    else:
        print(f"Perdiste. La palabra era {partida.palabra}.")


if __name__ == "__main__":
    main()
