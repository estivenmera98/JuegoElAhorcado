from string import ascii_uppercase


LETRAS_VALIDAS = ascii_uppercase + "Ñ"
VIDAS_INICIALES = 6


class Partida:
    def __init__(self, palabra):
        self.palabra = palabra
        self.vidas = VIDAS_INICIALES
        self.letras_usadas = set()

    @property
    def tablero(self):
        return " ".join(
            letra if letra in self.letras_usadas else "_"
            for letra in self.palabra
        )

    @property
    def ganada(self):
        return all(letra in self.letras_usadas for letra in self.palabra)

    @property
    def terminada(self):
        return self.ganada or self.vidas == 0

    def intentar(self, entrada):
        letra = entrada.strip().upper()
        if len(letra) != 1 or letra not in LETRAS_VALIDAS:
            return "invalida"
        if letra in self.letras_usadas:
            return "repetida"

        self.letras_usadas.add(letra)
        if letra in self.palabra:
            return "acierto"

        self.vidas -= 1
        return "fallo"
